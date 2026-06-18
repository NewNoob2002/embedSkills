#!/usr/bin/env python3
import json

print(json.dumps({
  "skill": "flash-openocd",
  "phase": "flash",
  "contracts": ["deployment_result"],
  "combines_with": ["build-cmake", "debug-gdb-openocd", "serial-monitor", "workflow"]
}, indent=2))
