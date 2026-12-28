from io import BytesIO
from unittest.mock import Mock

from packages.database.src.objects import Objects


def test_revision_objects(tmp_path, monkeypatch, expected_error):
    """本文と添付を版ごとに一度だけ書き、既存の原本を守り読込エラーでも応答を閉じる。"""
    from json import JSONDecodeError

    import boto3

    monkeypatch.delenv("BODY_BUCKET", raising=False)
    monkeypatch.setenv("WIKI_OBJECTS", str(tmp_path))
    payload = {"sections": [{"text": "原文"}], "attachments": [{"name": "試験.txt", "data": "YWJj"}]}
    local = Objects()
    local.save("one", payload)
    with expected_error(FileExistsError):
        local.save("one", {"text": "上書き"})
    local.save("two", {"text": "次版"})
    assert local.read("one") == payload
    assert local.read("two") == {"text": "次版"}
    with expected_error(FileNotFoundError):
        local.read("unknown")
    client = Mock()
    monkeypatch.setenv("BODY_BUCKET", "fixture")
    create = Mock(return_value=client)
    monkeypatch.setattr(boto3, "client", create)
    bucket = Objects()
    assert create.call_args.args == ("s3",)
    config = create.call_args.kwargs["config"]
    assert (config.connect_timeout, config.read_timeout, config.retries) == (2, 4, {"total_max_attempts": 1})
    bucket.save("one", payload)
    client.put_object.assert_called_once_with(
        Bucket="fixture", Key="revisions/one", Body=(tmp_path / "one").read_bytes(), IfNoneMatch="*"
    )
    stream = BytesIO(b"{")
    client.get_object.return_value = {"Body": stream}
    with expected_error(JSONDecodeError):
        bucket.read("one")
    assert stream.closed
    client.get_object.assert_called_once_with(Bucket="fixture", Key="revisions/one")
