"""Compatibility shim forwarding to ``pyminuit.minuit2.simplex``."""

import importlib as _importlib
import sys as _sys

_sys.modules[__name__] = _importlib.import_module("pyminuit.minuit2.simplex")
