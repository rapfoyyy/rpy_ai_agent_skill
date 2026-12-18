# Task Protocol v1
States: BACKLOG -> ANALYSIS -> READY -> IN_PROGRESS -> IN_REVIEW -> TESTING -> SECURITY_REVIEW -> AWAITING_APPROVAL -> DONE. Exceptional: BLOCKED, FAILED, CHANGES_REQUESTED, CANCELLED. Only allowed state transitions; no skipping. Rework invalidates stale evidence.
Each task records ID, objective, owner, risk, allowed/restricted scope, dependencies, acceptance criteria, evidence, approval, and deliverables.
A task cannot be marked DONE on a model claim alone. The local demo uses illustrative evidence; production must verify external CI/review artifacts and authenticated owner approval.
