#!/usr/bin/env python3
import json

print(json.dumps({
  "skill": "can-debug",
  "phase": "bus-validation",
  "contracts": ["bus_validation"],
  "combines_with": ["serial-monitor", "workflow", "peripheral-driver", "memory-analysis"]
}, indent=2))
