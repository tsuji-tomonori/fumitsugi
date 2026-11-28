import pytest

from packages.backend.src.wiki import Wiki
from packages.database.src.store import Objects, transaction


@pytest.fixture
def wiki(tmp_path, monkeypatch):
    monkeypatch.delenv("DSQL_HOST", raising=False)
    monkeypatch.delenv("BODY_BUCKET", raising=False)
    monkeypatch.delenv("QUEUE_URL", raising=False)
    monkeypatch.setenv("WIKI_DB", str(tmp_path / "db"))
    monkeypatch.setenv("WIKI_OBJECTS", str(tmp_path / "objects"))
    with transaction(write=True) as db:
        yield Wiki(db, Objects(), "owner")
