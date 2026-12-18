import pytest
from rapoy_core.models import Agent, Capability as C
from rapoy_core.registry import AgentRegistry


def test_duplicate_denied(registry):
    with pytest.raises(ValueError):
        registry.register(Agent("dev", "Imposter", frozenset({C.APPROVE})))


def test_unknown_denied(registry):
    with pytest.raises(PermissionError):
        registry.get("unknown")


def test_capability_denied(registry):
    with pytest.raises(PermissionError):
        registry.require("dev", C.APPROVE)
