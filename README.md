# RAPOY AI SYSTEM

A security-conscious, testable foundation for a multi-agent software engineering studio.

**Status:** working local MVP, not a production-ready autonomous agent platform. It does not yet call an LLM, execute arbitrary commands, deploy, or provide a web dashboard. Those capabilities require separately implemented, reviewed adapters.

## Quick start (Windows PowerShell)

1. Extract this ZIP.
2. Open the extracted `rapoy-ai-system` folder in Antigravity (File > Open Folder), or use any editor.
3. Install Python 3.11+ and run:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e ".[dev]"
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m rapoy_core demo
```

If `py` is unavailable, use `python` instead. The MVP itself has no paid API or external services.

## What works

- Registered, scoped agent identities and capabilities
- Task state machine with actor permissions, separation of duties, and immutable evidence records
- SQLite persistence and audit trail
- File read/write gateway using an isolated workspace root; protected files and symlinks denied
- Local deterministic demo, automated tests, CI
- Fail-closed design: no shell, internet, secrets, database, or deployment tool is exposed

## Important limitations

- Python-level file restrictions are not an OS sandbox. Run untrusted code only in a properly isolated container/VM, with nonprivileged credentials and resource/network limits.
- A Git worktree isolates source changes, not hostile execution.
- A local SQLite database is not tamper-proof. Production needs authenticated identities, a hardened audit store, concurrency control, and secure approval UI.
- A passing test suite cannot guarantee zero bugs. No AI output is automatically trusted.
- Do not put real API keys in this repository.

## Layout

- `src/rapoy_core/`: runnable foundation
- `tests/`: behavior and negative security tests
- `agents/`: agent charters
- `workflows/`: operating policies
- `standards/`: engineering and security rules
- `docs/`: architecture, threat model, implementation plan
- `examples/`: example task specification
- `.github/workflows/`: automated checks

## Demo

`python -m rapoy_core demo` creates a temporary workspace and database, registers three roles, runs a task through authorized transitions with evidence, and prints a JSON summary. It does not modify LINGROW or another project.

## Future integration

Read `docs/IMPLEMENTATION_PLAN.md` before connecting an LLM, terminal, network, secrets, deployment, or production data. All adapters must route through a trusted gateway and undergo independent review.
