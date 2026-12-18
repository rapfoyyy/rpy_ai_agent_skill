import pytest
from rapoy_core.models import Evidence, Status, Task
from rapoy_core.task_engine import TaskEngine


def task(tmp_path, status=Status.BACKLOG):
    return Task("T-1", "dev", tmp_path, status)


def test_cannot_skip_stages(registry, tmp_path):
    t = task(tmp_path)
    with pytest.raises(ValueError):
        TaskEngine(registry).transition(t, Status.DONE, "owner")
    assert t.status == Status.BACKLOG


def test_unregistered_actor_denied(registry, tmp_path):
    with pytest.raises(PermissionError):
        TaskEngine(registry).transition(task(tmp_path), Status.ANALYSIS, "fake")


def test_review_requires_evidence(registry, tmp_path):
    with pytest.raises(ValueError, match="review"):
        TaskEngine(registry).transition(task(tmp_path, Status.IN_REVIEW), Status.TESTING, "reviewer")


def test_developer_cannot_self_review(registry, tmp_path):
    with pytest.raises(PermissionError):
        TaskEngine(registry).record_evidence(
            task(tmp_path, Status.IN_REVIEW), "dev", Evidence("review", "x", "dev", True)
        )


def test_forged_issuer_denied(registry, tmp_path):
    with pytest.raises(PermissionError):
        TaskEngine(registry).record_evidence(
            task(tmp_path, Status.IN_REVIEW), "reviewer", Evidence("review", "x", "owner", True)
        )


def test_failing_evidence_denied(registry, tmp_path):
    with pytest.raises(ValueError):
        TaskEngine(registry).record_evidence(
            task(tmp_path, Status.IN_REVIEW), "reviewer",
            Evidence("review", "CI:42", "reviewer", False),
        )


def test_stale_evidence_cleared_on_rework(registry, tmp_path):
    t = task(tmp_path, Status.CHANGES_REQUESTED)
    t.evidence["review"] = Evidence("review", "old", "reviewer", True)
    TaskEngine(registry).transition(t, Status.IN_PROGRESS, "dev")
    assert t.evidence == {}


def test_full_flow(registry, tmp_path):
    t = task(tmp_path)
    engine = TaskEngine(registry)
    for s, actor in [(Status.ANALYSIS, "manager"), (Status.READY, "manager"),
                     (Status.IN_PROGRESS, "dev"), (Status.IN_REVIEW, "dev")]:
        engine.transition(t, s, actor)
    for kind, issuer, next_status in [
        ("review", "reviewer", Status.TESTING),
        ("tests", "reviewer", Status.SECURITY_REVIEW),
        ("security", "security", Status.AWAITING_APPROVAL),
        ("owner_approval", "owner", Status.DONE),
    ]:
        engine.record_evidence(t, issuer, Evidence(kind, f"run:{kind}", issuer, True))
        engine.transition(t, next_status, issuer)
    assert t.status == Status.DONE
    assert len(t.history) == 8
