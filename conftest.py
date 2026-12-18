import pytest
from rapoy_core.models import Agent, Capability as C, Operation
from rapoy_core.registry import AgentRegistry


@pytest.fixture
def registry():
    r = AgentRegistry()
    r.register(Agent("manager", "Manager", frozenset({C.PLAN})))
    r.register(Agent("dev", "Developer", frozenset({C.IMPLEMENT}),
                     frozenset({Operation.READ_FILE, Operation.WRITE_FILE})))
    r.register(Agent("reviewer", "Reviewer", frozenset({C.REVIEW, C.TEST})))
    r.register(Agent("security", "Security", frozenset({C.SECURITY_REVIEW})))
    r.register(Agent("owner", "Owner", frozenset({C.APPROVE})))
    return r
