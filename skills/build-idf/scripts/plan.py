#!/usr/bin/env python3
import json

print(json.dumps({
  "skill": "build-idf",
  "phase": "build",
  "contracts": ["build_output"],
  "environment_bootstrap": [
    "Use existing idf.py and IDF_PATH when valid.",
    "If missing on Unix, enumerate $HOME/esp and $HOME/.espressif candidates; do not choose arbitrarily when multiple versions exist.",
    "Activate the project-compatible export script in the same shell before idf.py; use export.ps1/export.bat or an initialized ESP-IDF shell on Windows."
  ],
  "combines_with": ["flash-idf", "serial-monitor", "memory-analysis", "static-analysis"]
}, indent=2))
