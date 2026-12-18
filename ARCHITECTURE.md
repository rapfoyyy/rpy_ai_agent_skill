# Architecture
MVP: trusted caller -> AgentRegistry -> TaskEngine -> FileGateway -> local SQLite TaskStore. All operations are synchronous and local. `demo` uses illustrative review evidence and does not execute models.
Future: Next.js dashboard -> authenticated API -> orchestrator/queue -> agent SDK adapters -> tool gateway -> isolated workspaces -> CI/review evidence verifier -> audited approval -> release adapter. PostgreSQL and worker queue only when justified.
Design rule: policy decisions must be enforced at every tool boundary, not by prompt wording. Owner approval must be bound to exact artifact/version and task.
