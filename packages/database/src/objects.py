"""本文と添付の保存。

入出力：版IDと本文・添付を受け取り、版単位で保存・取得する。
副作用：S3またはローカルの版別ファイルを読み書きする。
"""

import json
import os
from pathlib import Path


class Objects:
    def __init__(self):
        self.bucket = os.environ.get("BODY_BUCKET")
        if self.bucket:
            import boto3
            from botocore.config import Config

            self.s3 = boto3.client(
                "s3", config=Config(connect_timeout=2, read_timeout=4, retries={"total_max_attempts": 1})
            )

    def save(self, revision, payload):
        data = json.dumps(payload, ensure_ascii=False).encode()
        if self.bucket:
            self.s3.put_object(Bucket=self.bucket, Key="revisions/" + revision, Body=data, IfNoneMatch="*")
        else:
            path = Path(os.environ.get("WIKI_OBJECTS", "build/objects"))
            path.mkdir(exist_ok=True, parents=True)
            with (path / revision).open("xb") as dest:
                dest.write(data)

    def read(self, revision):
        if self.bucket:
            body = self.s3.get_object(Bucket=self.bucket, Key="revisions/" + revision)["Body"]
            try:
                return json.loads(body.read())
            finally:
                body.close()
        path = Path(os.environ.get("WIKI_OBJECTS", "build/objects")) / revision
        return json.loads(path.read_bytes())
