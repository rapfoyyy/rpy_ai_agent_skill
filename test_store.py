import pytest
from rapoy_core.models import Task
from rapoy_core.store import TaskStore


def test_store_roundtrip_and_missing(tmp_path):
    store = TaskStore(tmp_path / "state.sqlite")
    t = Task("T-1", "dev", tmp_path)
    store.save(t)
    assert store.load_snapshot("T-1")["status"] == "BACKLOG"
    with pytest.raises(KeyError):
        store.load_snapshot("unknown")
    store.close()
