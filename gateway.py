from dataclasses import dataclass
from pathlib import Path
from .models import Operation
from .registry import AgentRegistry

PROTECTED = frozenset({".git", ".env", ".ssh", ".aws", ".npmrc", "id_rsa", "id_ed25519"})


@dataclass(frozen=True)
class Decision:
    allowed: bool
    reason: str


class FileGateway:
    """Policy and limited local file operations, NOT an OS security sandbox.

    Only call with a trusted actor_id and trusted workspace assigned by the orchestrator.
    No agent-supplied context is accepted as an authorization source.
    Symlinks are denied, including the workspace root.
    """

    def __init__(self, registry: AgentRegistry, workspace: Path) -> None:
        self.registry = registry
        self.workspace = workspace.absolute()
        if not self.workspace.is_dir() or self.workspace.is_symlink():
            raise ValueError("Workspace must be an existing non-symlink directory")

    def authorize(self, actor_id: str, operation: Operation, relative: Path) -> Decision:
        actor = self.registry.get(actor_id)
        if operation not in actor.operations:
            return Decision(False, "Operation not granted")
        if relative.is_absolute() or not relative.parts or ".." in relative.parts:
            return Decision(False, "Only normalized workspace-relative paths are accepted")
        if any(p in PROTECTED or p.startswith(".env.") for p in relative.parts):
            return Decision(False, "Protected resource")
        current = self.workspace
        for part in relative.parts:
            current = current / part
            if current.is_symlink():
                return Decision(False, "Symlinks are not permitted")
        resolved_root = self.workspace.resolve(strict=True)
        resolved_target = current.resolve(strict=False)
        if not resolved_target.is_relative_to(resolved_root):
            return Decision(False, "Outside workspace")
        return Decision(True, "Allowed by local policy")

    def read_text(self, actor_id: str, relative: Path) -> str:
        decision = self.authorize(actor_id, Operation.READ_FILE, relative)
        if not decision.allowed:
            raise PermissionError(decision.reason)
        # For trusted local development only; no concurrent hostile filesystem writer.
        return (self.workspace / relative).read_text(encoding="utf-8")

    def write_text(self, actor_id: str, relative: Path, content: str) -> None:
        decision = self.authorize(actor_id, Operation.WRITE_FILE, relative)
        if not decision.allowed:
            raise PermissionError(decision.reason)
        target = self.workspace / relative
        if not target.parent.is_dir():
            raise FileNotFoundError("Parent directory must already exist")
        if target.exists():
            raise FileExistsError("MVP only creates new files; no overwrites")
        target.write_text(content, encoding="utf-8")
