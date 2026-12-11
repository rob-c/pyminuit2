"""Deprecated compatibility shim forwarding to pyminuit.minuit2 (v2.0.0)."""

from __future__ import annotations

import importlib as _importlib
import sys as _sys

_sys.modules[__name__] = _importlib.import_module("pyminuit.minuit2")
