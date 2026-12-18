from datetime import datetime, timezone
from .models import Capability, Evidence, Status, Task
from .registry import AgentRegistry

TRANSITIONS: dict[Status, set[Status]] = {
    Status.BACKLOG: {Status.ANALYSIS, Status.CANCELLED},
    Status.ANALYSIS: {Status.READY, Status.BLOCKED, Status.CANCELLED},
    Status.READY: {Status.IN_PROGRESS, Status.BLOCKED, Status.CANCELLED},
    Status.IN_PROGRESS: {Status.IN_REVIEW, Status.BLOCKED, Status.FAILED},
    Status.IN_REVIEW: {Status.TESTING, Status.CHANGES_REQUESTED},
    Status.TESTING: {Status.SECURITY_REVIEW, Status.CHANGES_REQUESTED},
    Status.SECURITY_REVIEW: {Status.AWAITING_APPROVAL, Status.CHANGES_REQUESTED},
    Status.AWAITING_APPROVAL: {Status.DONE, Status.CHANGES_REQUESTED},
    Status.CHANGES_REQUESTED: {Status.IN_PROGRESS, Status.CANCELLED},
    Status.BLOCKED: {Status.ANALYSIS, Status.CANCELLED},
    Status.FAILED: {Status.ANALYSIS, Status.CANCELLED},
    Status.DONE: set(),
    Status.CANCELLED: set(),
}
STAGE_CAPABILITY = {
    Status.ANALYSIS: Capability.PLAN,
    Status.READY: Capability.PLAN,
    Status.IN_PROGRESS: Capability.IMPLEMENT,
    Status.IN_REVIEW: Capability.IMPLEMENT,
    Status.TESTING: Capability.REVIEW,
    Status.SECURITY_REVIEW: Capability.TEST,
    Status.AWAITING_APPROVAL: Capability.SECURITY_REVIEW,
    Status.DONE: Capability.APPROVE,
}
STAGE_EVIDENCE = {
    Status.TESTING: ("review", Capability.REVIEW),
    Status.SECURITY_REVIEW: ("tests", Capability.TEST),
    Status.AWAITING_APPROVAL: ("security", Capability.SECURITY_REVIEW),
    Status.DONE: ("owner_approval", Capability.APPROVE),
}


class TaskEngine:
    def __init__(self, registry: AgentRegistry) -> None:
        self.registry = registry

    def record_evidence(self, task: Task, actor_id: str, evidence: Evidence) -> None:
        kind_caps = {
            "review": Capability.REVIEW,
            "tests": Capability.TEST,
            "security": Capability.SECURITY_REVIEW,
            "owner_approval": Capability.APPROVE,
        }
        required = kind_caps.get(evidence.kind)
        if required is None or not evidence.reference.strip() or not evidence.passed:
            raise ValueError("Unsupported, empty, or failing evidence")
        self.registry.require(actor_id, required)
        if actor_id != evidence.issued_by:
            raise PermissionError("Evidence issuer mismatch")
        if actor_id == task.owner_id and evidence.kind in {"review", "tests", "security", "owner_approval"}:
            raise PermissionError("Task owner cannot self-verify")
        if evidence.kind == "owner_approval" and task.status != Status.AWAITING_APPROVAL:
            raise ValueError("Owner approval only at approval stage")
        task.evidence[evidence.kind] = evidence

    def transition(self, task: Task, target: Status, actor_id: str) -> None:
        self.registry.get(actor_id)
        if target not in TRANSITIONS[task.status]:
            raise ValueError(f"Invalid transition: {task.status.value} -> {target.value}")
        capability = STAGE_CAPABILITY.get(target)
        if capability:
            self.registry.require(actor_id, capability)
        if target == Status.DONE and actor_id == task.owner_id:
            raise PermissionError("Implementer cannot approve own work")
        if target in STAGE_EVIDENCE:
            kind, expected_capability = STAGE_EVIDENCE[target]
            proof = task.evidence.get(kind)
            if not proof or not proof.passed or not proof.reference.strip():
                raise ValueError(f"Missing valid {kind} evidence")
            self.registry.require(proof.issued_by, expected_capability)
            if proof.issued_by == task.owner_id:
                raise PermissionError("Evidence must be independent")
        previous = task.status
        task.status = target
        task.history.append({
            "at": datetime.now(timezone.utc).isoformat(),
            "actor": actor_id,
            "from": previous.value,
            "to": target.value,
        })
        if target in {Status.IN_PROGRESS, Status.ANALYSIS} and previous in {
            Status.CHANGES_REQUESTED, Status.BLOCKED, Status.FAILED
        }:
            task.evidence.clear()  # stale approvals cannot be reused
