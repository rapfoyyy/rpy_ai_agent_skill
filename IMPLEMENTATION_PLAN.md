# Implementation Plan
0. Run baseline tests and demo; record results.
1. Add authenticated owner/dashboard identity and trusted actor binding. Do not take actor_id directly from model output.
2. Replace illustrative evidence with signed or API-verified CI/review records bound to commit SHA, task and expiration; protect immutable audit log.
3. Add transactional state transitions with optimistic concurrency and PostgreSQL.
4. Build isolated per-task container/VM execution: non-root, read-only base, restricted mounts, network egress policy, quotas, timeouts, cleanup, no production secrets.
5. Implement a small allowlisted tool adapter through the trusted gateway; audit request, decision, execution result and redaction.
6. Integrate one actual model-backed Manager and one Developer. Test injection, denial, timeouts, retries, cost ceilings and cancellation before adding roles.
7. Add independent QA/Security reviewer and CI evidence gate.
8. Build Next.js dashboard with task board, evidence viewer, approvals and audit history.
9. Add queue/worker and concurrency controls. Git branch/worktree collision detection and merge queue.
10. Add deployment adapter only after authenticated human approval, staging verification, rollback and incident runbooks.
Each milestone needs negative tests, documentation and manual review. Do not promise zero bugs.
