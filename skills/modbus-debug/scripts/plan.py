#!/usr/bin/env python3
import json

print(json.dumps({
  "skill": "modbus-debug",
  "phase": "bus-validation",
  "contracts": ["bus_validation"],
  "combines_with": ["serial-monitor", "visa-debug", "workflow", "peripheral-driver"]
}, indent=2))
