"""OpenFermion-Psi4 adapter backed by https://qpu.uuidna.com/api/mcp."""

from __future__ import annotations

from typing import Any
from .mcp_client import call_tool

REPOSITORY = "OpenFermion-Psi4"


def quantumlib_metadata(endpoint: str | None = None) -> dict[str, Any]:
    return call_tool("quantumlib", {"repository": REPOSITORY, "documentation": True}, endpoint=endpoint)


def tutorial_hydrogen(bond_length: float = 0.7, endpoint: str | None = None) -> dict[str, Any]:
    return call_tool("chemistry-simulation", {"bond_length": bond_length}, endpoint=endpoint)
