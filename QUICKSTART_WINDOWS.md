# Start here, Bos Rapoy

1. Extract `RAPOY_AI_SYSTEM_Starter.zip` using Windows **Extract All**.
2. In Antigravity: **File > Open Folder**, choose the extracted `rapoy-ai-system` directory.
3. Read `README.md` and `AGENTS.md`.
4. Open a terminal in that folder, then:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e ".[dev]"
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m rapoy_core demo
```

If the terminal isn't available in Antigravity, open the folder in Windows File Explorer, click its address bar, type `powershell`, and press Enter.

**No Python installed?** Install a current Python 3.11+ from its official site, then reopen PowerShell. If `py` is not recognized, replace it with `python`.

This is a functioning local MVP, not 19 connected autonomous AI agents. Do not paste real secrets into it or give it production access. The demo's evidence is illustrative, not a real external review.
