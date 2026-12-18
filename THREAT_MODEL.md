# Threat Model (initial)
Assets: source code, secrets, CI credentials, production data, task/evidence integrity, audit logs.
Adversaries/failures: malicious prompt injection in files/tools; compromised agent; forged role/evidence; symlink/path escape; command injection; cross-task data leakage; unsafe merge; dependency compromise; stale approvals; runaway cost; destructive retry; log leakage.
Controls now: registered identities in a local trusted demo, deny-by-default operations, workspace-relative path policy, protected files, symlink denial, no terminal/network/deploy adapters, task stage checks, separate reviewer roles, tests.
Residual risks: Python filesystem TOCTOU; local DB tampering; agent context not cryptographically authenticated; no real CI evidence verification; no container sandbox; no production auth; no distributed locking. Do not connect untrusted execution or production credentials until addressed.
