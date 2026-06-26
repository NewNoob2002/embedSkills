#!/usr/bin/env python3
import json

print(json.dumps({
  "skill": "build-idf",
  "phase": "build",
  "contracts": ["build_output"],
  "environment_bootstrap": [
    "Use existing idf.py and IDF_PATH when valid.",
    "If missing, search $HOME/esp and $HOME/.espressif for */esp-idf/export.sh.",
    "Set IDF_PATH to the directory containing export.sh and source export.sh in the same shell before idf.py."
  ],
  "combines_with": ["flash-idf", "serial-monitor", "memory-analysis", "static-analysis"]
}, indent=2))
