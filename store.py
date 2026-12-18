import json
import sqlite3
from pathlib import Path
from .models import Task


class TaskStore:
    """Local demo persistence; not a multi-worker authorization boundary."""

    def __init__(self, path: Path) -> None:
        self.db = sqlite3.connect(path)
        self.db.execute("PRAGMA foreign_keys=ON")
        self.db.execute(
            "CREATE TABLE IF NOT EXISTS tasks (id TEXT PRIMARY KEY, snapshot TEXT NOT NULL)"
        )
        self.db.execute(
            "CREATE TABLE IF NOT EXISTS audit (id INTEGER PRIMARY KEY AUTOINCREMENT, "
            "task_id TEXT NOT NULL, event TEXT NOT NULL)"
        )
        self.db.commit()

    def save(self, task: Task) -> None:
        snapshot = {
            "task_id": task.task_id, "owner_id": task.owner_id,
            "workspace": str(task.workspace), "status": task.status.value,
            "evidence": {k: vars(v) for k, v in task.evidence.items()},
            "history": task.history,
        }
        with self.db:
            self.db.execute(
                "INSERT INTO tasks(id,snapshot) VALUES (?,?) "
                "ON CONFLICT(id) DO UPDATE SET snapshot=excluded.snapshot",
                (task.task_id, json.dumps(snapshot)),
            )
            if task.history:
                self.db.execute(
                    "INSERT INTO audit(task_id,event) VALUES (?,?)",
                    (task.task_id, json.dumps(task.history[-1])),
                )

    def load_snapshot(self, task_id: str) -> dict:
        row = self.db.execute(
            "SELECT snapshot FROM tasks WHERE id=?", (task_id,)
        ).fetchone()
        if row is None:
            raise KeyError(task_id)
        return json.loads(row[0])

    def audit(self, task_id: str) -> list[dict]:
        rows = self.db.execute(
            "SELECT event FROM audit WHERE task_id=? ORDER BY id", (task_id,)
        ).fetchall()
        return [json.loads(row[0]) for row in rows]

    def close(self) -> None:
        self.db.close()
