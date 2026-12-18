from dataclasses import dataclass, field
from enum import Enum
from pathlib import Path


class Capability(str, Enum):
    PLAN = "plan"
    IMPLEMENT = "implement"
    REVIEW = "review"
    TEST = "test"
    SECURITY_REVIEW = "security_review"
    APPROVE = "approve"


class Operation(str, Enum):
    READ_FILE = "filesystem.read"
    WRITE_FILE = "filesystem.write"


class Status(str, Enum):
    BACKLOG = "BACKLOG"
    ANALYSIS = "ANALYSIS"
    READY = "READY"
    IN_PROGRESS = "IN_PROGRESS"
    IN_REVIEW = "IN_REVIEW"
    TESTING = "TESTING"
    SECURITY_REVIEW = "SECURITY_REVIEW"
    AWAITING_APPROVAL = "AWAITING_APPROVAL"
    DONE = "DONE"
    BLOCKED = "BLOCKED"
    FAILED = "FAILED"
    CHANGES_REQUESTED = "CHANGES_REQUESTED"
    CANCELLED = "CANCELLED"


@dataclass(frozen=True)
class Agent:
    agent_id: str
    role: str
    capabilities: frozenset[Capability]
    operations: frozenset[Operation] = frozenset()


@dataclass(frozen=True)
class Evidence:
    kind: str
    reference: str
    issued_by: str
    passed: bool


@dataclass
class Task:
    task_id: str
    owner_id: str
    workspace: Path
    status: Status = Status.BACKLOG
    evidence: dict[str, Evidence] = field(default_factory=dict)
    history: list[dict[str, str]] = field(default_factory=list)
