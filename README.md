# RAPOY AI SYSTEM

**A security-conscious foundation for a modular, multi-agent software engineering system.**

RAPOY AI SYSTEM is a structured engineering framework designed to organize, coordinate, and govern specialized AI agents throughout the software development lifecycle.

Its goal is to establish a controlled environment where specialized agents can operate under defined responsibilities, permissions, workflows, engineering standards, and security policies.

## Project Status

**Working Local MVP — Not Production Ready**

The current implementation provides a functional local foundation for agent management, task orchestration, permission enforcement, evidence tracking, and controlled file operations.

It does not yet include live LLM integration, autonomous command execution, deployment capabilities, or a web dashboard.

## Core Capabilities

- **Agent Registry:** Registered agent identities with scoped capabilities and permissions.
- **Task Orchestration:** Structured task lifecycle with authorized state transitions.
- **Access Control:** Actor permissions and separation of duties.
- **Evidence Tracking:** Immutable task evidence records and audit history.
- **File Gateway:** Controlled file operations within an isolated workspace root.
- **Persistence:** Local SQLite database for task and audit records.
- **Security Controls:** Fail-closed architecture with restricted tool access.
- **Automated Testing:** Behavioral tests and negative security tests.
- **CI Integration:** Automated repository checks.

## System Architecture

The current MVP follows a local, controlled architecture:

`Trusted Caller → Agent Registry → Task Engine → File Gateway → SQLite Task Store`

Each component has a defined responsibility and operates within explicit boundaries.

Future architecture may introduce:
- LLM and agent SDK integration.
- Authenticated API and orchestration services.
- Web-based management dashboard.
- Isolated execution environments.
- CI/CD and deployment adapters.
- Human approval and review interfaces.

These capabilities are planned extensions, not currently implemented features.

## Agent Organization

The repository defines specialized agent roles covering different areas of software engineering:

- Architecture
- Backend Development
- Frontend Development
- UI/UX Design
- Database Engineering
- Security
- Quality Assurance
- DevOps
- Performance
- Accessibility
- Creative Direction
- Content
- Integration
- Release Management

These are currently agent specifications and operational charters, not independently deployed autonomous agents.

## Engineering Standards

RAPOY AI SYSTEM includes centralized standards covering:

- Code quality
- Runtime security
- Testing practices
- Anti-slop engineering principles

Operational workflows define task delegation, review policies, security gates, failure recovery, and release procedures.

## Repository Structure

```text
rapoy-ai-system/
├── .github/       CI workflows
├── agents/        Specialized agent charters
├── docs/          Architecture and technical documentation
├── examples/      Example task specifications
├── scripts/       Development utilities
├── src/           Core system implementation
├── standards/     Engineering and security standards
├── tests/         Automated test suite
├── workflows/     Operational workflows
│
├── AGENTS.md
├── ENGINEERING_STANDARDS.md
├── QUICKSTART_WINDOWS.md
├── pyproject.toml
└── README.md
```

## Technical Foundation

- Python 3.11+
- SQLite
- Pytest
- Ruff
- GitHub Actions

The current MVP does not require paid APIs or external services.

## Security Principles

Security is a foundational design requirement.

- Least-privilege access.
- Explicit capability boundaries.
- Separation of duties.
- Controlled file operations.
- Fail-closed behavior.
- Auditable task transitions.
- Independent review before privileged integrations.

**Important:** Python-level file restrictions are not an operating-system sandbox. Untrusted code requires properly isolated execution environments with restricted credentials and resource/network limits.

A local SQLite database is also not tamper-proof. Production deployment requires additional security infrastructure.

## Development & Testing

The project can be installed and tested locally using Python 3.11+.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e ".[dev]"
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m rapoy_core demo
```

The local demo runs a deterministic task workflow and produces a JSON summary without modifying external projects.

## Development Roadmap

Future development is guided by `docs/IMPLEMENTATION_PLAN.md`.

Priority areas include:
1. Strengthening identity and authorization.
2. Implementing reviewed LLM and agent adapters.
3. Developing controlled execution environments.
4. Building authenticated orchestration services.
5. Introducing human approval and production audit infrastructure.
6. Developing a centralized management dashboard.

All privileged integrations must operate through trusted gateways and undergo independent security review.

---

**RAPOY AI SYSTEM**  
*Structured Intelligence. Controlled Execution. Reliable Engineering.*
