"""明示したアカウントの予約同時実行枠を読み取り、非公開で検証する。"""

import json
import os
import re
import subprocess
from datetime import UTC, datetime
from pathlib import Path
from tempfile import NamedTemporaryFile

from packages.tools.ci.capacity import REPORT, TEMPLATE, sha_file, validate_report
from packages.tools.ci.obligation_scope import unique

DESTINATION = Path("build/private/lambda-capacity.json")
RESOURCE = "https://docs.aws.amazon.com/lambda/latest/api/API_GetAccountSettings.html"
RESERVE = "https://docs.aws.amazon.com/lambda/latest/dg/configuration-concurrency.html"
SHARED = 100


def projection(limit, free, planned):
    if any(type(n) is not int or n < 0 for n in (limit, free, planned)) or free > limit:
        raise ValueError("割当・未予約数・追加見込みのいずれかが不正です。")
    available = max(0, free - SHARED)
    return {
        "quota": limit,
        "already_reserved": limit - free,
        "unreserved": free,
        "reserve_for_shared": SHARED,
        "available_for_new_reservations": available,
        "planned_additional": planned,
        "remaining": available - planned,
        "fits": available >= planned,
    }


def read_artifact(root, sha):
    record = json.loads((root / "distribution-core.json").read_bytes(), object_pairs_hook=unique)
    source = record["source"]
    if (
        not re.fullmatch(r"[a-f0-9]{40}", sha)
        or source["sha"] != sha
        or source["event"] != "push"
        or source["repository"] != "tsuji-tomonori/fumitsugi"
        or source["pr"] != ""
        or not re.fullmatch(r"[1-9]\d*", source["run"])
        or type(record["attempt"]) is not int
        or record["attempt"] < 1
    ):
        raise ValueError("指定した統合版の配布物を選択してください。")
    for name in (REPORT, TEMPLATE):
        if sha_file(root / name) != record["files"][name.as_posix()]:
            raise ValueError("配布物の容量記録または合成結果に差があります。")
    template = json.loads((root / TEMPLATE).read_bytes(), object_pairs_hook=unique)
    report = json.loads((root / REPORT).read_bytes(), object_pairs_hook=unique)
    valid = validate_report(template, report, source, sha_file(root / TEMPLATE))
    return {
        "sha": sha,
        "run": source["run"],
        "attempt": record["attempt"],
        "template_sha256": valid["template_sha256"],
        "planned": valid["reserved_concurrency"],
    }


def regional_client(session, service, region, config):
    client = session.client(service, region_name=region, config=config)
    suffix = "amazonaws.com.cn" if region.startswith("cn-") else "amazonaws.com"
    if client.meta.endpoint_url != f"https://{service}.{region}.{suffix}" or client.meta.region_name != region:
        raise ValueError("指定したリージョンの標準エンドポイントが必要です。")
    return client


def observe(session, account, region, planned):
    from botocore.config import Config

    if not re.fullmatch(r"\d{12}", account) or not re.fullmatch(r"[a-z]{2}(-[a-z]+){1,3}-\d+", region):
        raise ValueError("対象アカウントとリージョンを明示してください。")
    config = Config(
        connect_timeout=5,
        read_timeout=10,
        retries={"mode": "standard", "total_max_attempts": 2},
    )
    sts = regional_client(session, "sts", region, config)
    if sts.get_caller_identity()["Account"] != account:
        raise ValueError("対象アカウントと認証先が一致しません。")
    client = regional_client(session, "lambda", region, config)
    result = client.get_account_settings()
    if result["ResponseMetadata"]["HTTPStatusCode"] != 200:
        raise ValueError("Lambdaの割当を確認できません。")
    limit = result["AccountLimit"]
    return projection(limit["ConcurrentExecutions"], limit["UnreservedConcurrentExecutions"], planned)


def save(path, report):
    path.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(mode="w", dir=path.parent, delete=False) as temp:
        json.dump(report, temp, ensure_ascii=False, sort_keys=True)
        temp.write("\n")
    Path(temp.name).replace(path)


def main():
    import boto3
    from botocore.exceptions import BotoCoreError, ClientError

    sha = subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip()
    snapshot = {"status": "未取得", "reservation": None, "sha": sha, "endpoint": RESOURCE, "policy": RESERVE}
    try:
        region = os.environ["AWS_REGION"]
        binding = read_artifact(Path(os.environ["FUMITSUGI_DISTRIBUTION"]), sha)
        values = observe(boto3.Session(), os.environ["FUMITSUGI_QUOTA_ACCOUNT"], region, binding["planned"])
    except BotoCoreError, ClientError, KeyError, ValueError, OSError, TypeError:
        save(DESTINATION, snapshot | {"at": datetime.now(UTC).isoformat()})
        raise SystemExit("配布版・対象・取得権限と割当を確認できません。残量は未取得です。") from None
    save(
        DESTINATION,
        snapshot
        | {
            "status": "取得済",
            "region": region,
            "account_checked": True,
            "at": datetime.now(UTC).isoformat(),
            "source": binding,
            "reservation": values,
        },
    )
    if not values["fits"]:
        raise SystemExit("追加を見込んだ予約数が予約可能な残量を超えています。")
    print(f"予約同時実行の照合結果を {DESTINATION} に保存しました。")


if __name__ == "__main__":
    main()
