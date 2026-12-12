"""合成構成と一時ディレクトリで文書の復元経路を演習する。"""

import json
import os
import shutil
from pathlib import Path
from tempfile import TemporaryDirectory
from time import time_ns
from unittest.mock import patch

from packages.backend.src import worker
from packages.backend.src.wiki import Problem, Wiki
from packages.database.src.store import Objects, transaction
from packages.tools.ci.capacity import references


def configuration(template):
    resources = template["Resources"]

    def select(kind):
        return [r["Properties"] for r in resources.values() if r["Type"] == "AWS::" + kind]

    [api] = [p for p in select("Lambda::Function") if p.get("Handler") == "packages.backend.src.api.handler"]
    [consumer] = [
        p for p in select("Lambda::Function") if p.get("Handler") == "packages.backend.src.worker.consume"
    ]
    env = api["Environment"]["Variables"]
    dest = consumer["Environment"]["Variables"]
    [mapping] = select("Lambda::EventSourceMapping")
    queue = env["QUEUE_URL"]["Ref"]
    bucket = env["BODY_BUCKET"]["Ref"]
    if (
        resources[bucket]["Type"] != "AWS::S3::Bucket"
        or resources[queue]["Type"] != "AWS::SQS::Queue"
        or queue not in references(mapping["EventSourceArn"])
        or not 1 <= mapping["BatchSize"] <= 10
        or any(env[k] != dest[k] for k in ("BODY_BUCKET", "DSQL_HOST"))
    ):
        raise ValueError("本文・キュー・DB参照が一致しません。")
    routes = [r for r in select("ApiGatewayV2::Route") if "/api" in r["RouteKey"]]
    if not routes or any(r.get("AuthorizationType") != "JWT" for r in routes):
        raise ValueError("入口に認証がありません。")
    actions = set()
    for policy in select("IAM::Policy"):
        for stmt in policy["PolicyDocument"]["Statement"]:
            if stmt["Effect"] == "Allow":
                values = stmt["Action"]
                actions.update([values] if isinstance(values, str) else values)
    if not {"sqs:SendMessage", "sqs:ReceiveMessage", "dsql:DbConnect"} <= actions:
        raise ValueError("必要な許可がありません。")
    return queue, bucket, mapping["BatchSize"]


def group(w, kind="プロジェクト", **changes):
    return w.group(
        {
            "kind": kind,
            "name": kind,
            "leaders": [w.me],
            "members": [],
            "parent": None,
            "viewers": [],
            "steps": [],
            "expected": 0,
            **changes,
        }
    )


def doc(w, project, **changes):
    return w.document({"project": project["id"], "steps": [], "viewers": [], "expected": 0, **changes})


def update(w, document, text="復旧手順を実行します。"):
    return w.revise(
        document["id"],
        {
            "title": "復旧手順",
            "expected": document["sequence"],
            "sections": [{"heading": "復旧", "text": text}],
            "attachments": [{"name": "手順.txt", "data": "YWJj"}],
        },
    )


def drill(template, account="111111111111", budget=0):

    if (
        account != "111111111111"
        or budget != 0
        or any(os.getenv(k) for k in ("DSQL_HOST", "BODY_BUCKET", "QUEUE_URL", "ENCODER"))
    ):
        raise ValueError("隔離した合成環境だけを指定してください。")
    queue, bucket, batch = configuration(template)
    with TemporaryDirectory(prefix="fumitsugi-drill-") as tmp:
        root = Path(tmp)
        live = root / "synthetic"
        live.mkdir()
        restore = root / "restored"

        def target(path):
            return patch.dict(os.environ, WIKI_DB=str(path / "db"), WIKI_OBJECTS=str(path / bucket))

        with target(live), transaction(True) as db:
            w = Wiki(db, Objects(), "owner")
            readers = group(w, "部署", members=["reader", "lead"])
            project = group(w, leaders=["owner", "lead"], viewers=[readers["id"]])
            item = update(w, doc(w, project, steps=[project["id"]]))
            key = item["id"]
            version = item["draft"]
            w.me = "lead"
            w.vote(key, version, True)
            w.me = "reader"
            assert w.read(key)["id"] == version
            w.me = "owner"
            w.group({**readers, "members": ["lead"], "expected": 1}, readers["id"])
            audit = db.rows("audit")
            assert audit
        point = time_ns()
        shutil.copytree(live, root / "snapshot")
        start = time_ns()
        shutil.copytree(root / "snapshot", restore)
        with target(restore):
            with transaction() as db:
                assert db.rows("audit") == audit
                assert db.get("rev", version)["votes"] == ["lead"]
                w = Wiki(db, Objects(), "owner")
                assert w.read(key, attachment="手順.txt")["data"] == "YWJj"
                w.me = "reader"
                try:
                    w.read(key)
                except Problem:
                    pass
                else:
                    raise AssertionError("失効した閲覧権が復活しました。")
                messages = [dict(body=j["id"], messageId=j["id"], eventSourceARN=queue) for j in db.rows("outbox")]
            assert messages and len(messages) <= batch
            for _ in range(2):
                assert worker.consume({"Records": messages}, None) == {"batchItemFailures": []}
            with transaction() as db:
                assert not db.rows("outbox")
                assert [r["id"] for r in db.rows("notice")] == [version]
                assert db.get("index", version)["sections"] == Objects().read(version)["sections"]
        resumed = time_ns()
    assert not root.exists()
    return dict(
        mode="合成・ローカル",
        production=False,
        unavailable=["AWS IAM実行", "DSQL実機", "S3実機", "SQS実機"],
        point=point,
        start=start,
        resumed=resumed,
        deleted=time_ns(),
        rpo_ns=start - point,
        rto_ns=resumed - start,
    )


if __name__ == "__main__":
    import sys

    print(
        json.dumps(
            drill(json.loads(Path(sys.argv[1]).read_text()), sys.argv[2], int(sys.argv[3])), ensure_ascii=False
        )
    )
