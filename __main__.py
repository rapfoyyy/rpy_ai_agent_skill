import json
from pathlib import Path
from tempfile import TemporaryDirectory
from .models import Agent, Capability as C, Evidence, Operation, Status, Task
from .registry import AgentRegistry
from .task_engine import TaskEngine
from .gateway import FileGateway
from .store import TaskStore


def demo() -> None:
    with TemporaryDirectory(prefix="rapoy-demo-") as directory:
        workspace = Path(directory)
        registry = AgentRegistry()
        registry.register(Agent("manager", "Manager", frozenset({C.PLAN})))
        registry.register(Agent("developer", "Developer", frozenset({C.IMPLEMENT}),
                                frozenset({Operation.READ_FILE, Operation.WRITE_FILE})))
        registry.register(Agent("reviewer", "Reviewer", frozenset({C.REVIEW, C.TEST})))
        registry.register(Agent("security", "Security", frozenset({C.SECURITY_REVIEW})))
        registry.register(Agent("owner", "Owner", frozenset({C.APPROVE})))
        engine = TaskEngine(registry)
        gateway = FileGateway(registry, workspace)
        task = Task("DEMO-001", "developer", workspace)
        store = TaskStore(workspace / "demo.sqlite")
        gateway.write_text("developer", Path("hello.txt"), "RAPOY AI SYSTEM demo\n")
        for status, actor in [
            (Status.ANALYSIS, "manager"), (Status.READY, "manager"),
            (Status.IN_PROGRESS, "developer"), (Status.IN_REVIEW, "developer")
        ]:
            engine.transition(task, status, actor)
            store.save(task)
        for kind, issuer, target, actor in [
            ("review", "reviewer", Status.TESTING, "reviewer"),
            ("tests", "reviewer", Status.SECURITY_REVIEW, "reviewer"),
            ("security", "security", Status.AWAITING_APPROVAL, "security"),
            ("owner_approval", "owner", Status.DONE, "owner"),
        ]:
            engine.record_evidence(task, issuer, Evidence(kind, f"demo:{kind}", issuer, True))
            engine.transition(task, target, actor)
            store.save(task)
        print(json.dumps({
            "task": store.load_snapshot(task.task_id)["task_id"],
            "status": task.status.value,
            "audit_events": len(store.audit(task.task_id)),
            "file_content": gateway.read_text("developer", Path("hello.txt")).strip(),
            "notice": "Demonstration evidence only; no real CI/security scan or LLM execution",
        }, indent=2))
        store.close()


def main() -> None:
    import argparse
    parser = argparse.ArgumentParser(description="RAPOY AI SYSTEM local MVP")
    parser.add_argument("command", choices=["demo"])
    args = parser.parse_args()
    if args.command == "demo":
        demo()


if __name__ == "__main__":
    main()
