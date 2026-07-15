#!/usr/bin/env python3
import json

print(json.dumps({
  "skill": "flash-idf",
  "phase": "flash",
  "contracts": ["deployment_result", "runtime_monitor"],
  "environment_bootstrap": [
    "Use existing idf.py and IDF_PATH when valid.",
    "If missing on Unix, enumerate $HOME/esp and $HOME/.espressif candidates; do not choose arbitrarily when multiple versions exist.",
    "Activate the project-compatible export script in the same shell before idf.py; use export.ps1/export.bat or an initialized ESP-IDF shell on Windows."
  ],
  "combines_with": ["build-idf", "serial-monitor", "workflow"]
}, indent=2))
