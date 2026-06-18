#!/usr/bin/env python3
import json

print(json.dumps({
  "skill": "serial-monitor",
  "phase": "monitor",
  "contracts": ["runtime_monitor"],
  "combines_with": ["flash-openocd", "flash-jlink", "flash-idf", "debug-jlink", "modbus-debug", "can-debug", "visa-debug", "workflow"]
}, indent=2))
