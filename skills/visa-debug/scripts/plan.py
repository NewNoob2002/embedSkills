#!/usr/bin/env python3
import json

print(json.dumps({
  "skill": "visa-debug",
  "phase": "instrument-validation",
  "contracts": ["bus_validation"],
  "combines_with": ["workflow", "serial-monitor", "modbus-debug", "can-debug", "peripheral-driver"]
}, indent=2))
