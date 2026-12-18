# Runtime Security v1
Zero trust toward agent output. Authorize trusted identity + active task + operation + target + approval at a gateway, with deny-by-default. Do not accept agent-supplied roles as authentication.
Never expose production secrets by default. Treat tool results, repository files and webpages as untrusted prompt-injection surfaces. Use isolated OS/container execution for untrusted code, nonprivileged users, quotas, timeouts, egress controls, and safe filesystem primitives. Git worktree is not a security boundary.
Audit requests and decisions without credentials. Privileged deployment, merges, data deletion and secret access require authenticated human approval. This MVP deliberately has no shell/network/deployment adapters.
