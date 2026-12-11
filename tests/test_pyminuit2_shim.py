"""Verify pyminuit2 forwards cleanly to pyminuit.minuit2."""

import importlib

def test_shim_forwards() -> None:
    assert importlib.import_module("pyminuit2") is importlib.import_module("pyminuit.minuit2")
