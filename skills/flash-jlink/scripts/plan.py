#!/usr/bin/env python3
import json

print(json.dumps({
  "skill": "flash-jlink",
  "phase": "flash",
  "contracts": ["deployment_result"],
  "combines_with": ["build-cmake", "debug-jlink", "serial-monitor", "workflow"]
}, indent=2))
