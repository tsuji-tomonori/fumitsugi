"""合成データによる本番検証が成功した版を、非公開の配備記録に保存する。"""

import json
import sys
from pathlib import Path

from packages.tools.ci.release import marker


def persist(client, bucket, sha):
    from botocore.exceptions import ClientError

    body = json.dumps(marker(sha) | {"lifecycle": "success"}, sort_keys=True).encode()
    key = f"commits/{sha}/production.json"
    try:
        client.put_object(Bucket=bucket, Key=key, Body=body, IfNoneMatch="*", ContentType="application/json")
    except ClientError as exc:
        if exc.response["Error"]["Code"] != "PreconditionFailed":
            raise
    stream = client.get_object(Bucket=bucket, Key=key)["Body"]
    try:
        if stream.read() != body:
            raise ValueError("保存された検証記録が統合版と一致しません。")
    finally:
        stream.close()


if __name__ == "__main__":
    import boto3

    bucket = json.loads(Path(sys.argv[1]).read_text())["Fumitsugi"]["VerificationBucket"]
    persist(boto3.client("s3"), bucket, sys.argv[2])
