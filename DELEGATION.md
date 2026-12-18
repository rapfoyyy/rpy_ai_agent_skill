# Delegation Protocol v1
Manager issues task contracts with task ID, role, objective, acceptance criteria, workspace, explicit permissions, dependencies, deadline/budget, and expected output.
Use separate branches/worktrees for parallel changes; worktrees are not sandboxes. Detect conflicting files and shared migrations. Independent reviewers cannot approve their own implementation.
All handoffs include changed paths, commands actually run, test results, risks, blockers, and rollback notes. Failed or timed-out tasks stop and escalate; no unbounded retry loops.
