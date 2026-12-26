from contextlib import closing, contextmanager
from sqlite3 import connect

import pytest
from delivery import IndexRevision, Notice, Work, correlation, dispatch_map
from lagom import Container


def test_replay(tmp_path):
    path = tmp_path / "worker.db"
    with closing(connect(path)) as db:
        db.execute("CREATE TABLE effects(event_id TEXT PRIMARY KEY, revision INTEGER)")

        @contextmanager
        def begin():
            try:
                yield
            finally:
                db.rollback()

        class Index(IndexRevision):
            def execute(self, event_id, revision_id):
                db.execute(
                    "INSERT OR IGNORE INTO effects VALUES (?, ?)",
                    (event_id, revision_id),
                )
                if revision_id < 0:
                    raise ValueError
                db.commit()

        container = Container()
        container[Work] = Work(begin)
        container[IndexRevision] = Index()
        kind = "revision.published.v1"
        handle = dispatch_map(container)[kind]
        with pytest.raises(ValueError):
            handle(Notice(kind, "1", "a", -1))
        for trace in ("b", "c"):
            handle(Notice(kind, "1", trace, 2))
        assert db.execute("SELECT * FROM effects").fetchall() == [("1", 2)]
        with pytest.raises(LookupError):
            correlation.get()
