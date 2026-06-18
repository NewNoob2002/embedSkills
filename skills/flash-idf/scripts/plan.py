#!/usr/bin/env python3
import json

print(json.dumps({
  "skill": "flash-idf",
  "phase": "flash",
  "contracts": ["deployment_result", "runtime_monitor"],
  "combines_with": ["build-idf", "serial-monitor", "workflow"]
}, indent=2))
