from .models import Agent, Capability


class AgentRegistry:
    def __init__(self) -> None:
        self._agents: dict[str, Agent] = {}

    def register(self, agent: Agent) -> None:
        if not agent.agent_id.strip() or not agent.role.strip():
            raise ValueError("Agent identity and role are required")
        if agent.agent_id in self._agents:
            raise ValueError("Duplicate agent ID")
        self._agents[agent.agent_id] = agent

    def get(self, agent_id: str) -> Agent:
        try:
            return self._agents[agent_id]
        except KeyError:
            raise PermissionError("Unregistered actor") from None

    def require(self, agent_id: str, capability: Capability) -> Agent:
        agent = self.get(agent_id)
        if capability not in agent.capabilities:
            raise PermissionError(f"Actor lacks {capability.value} capability")
        return agent
