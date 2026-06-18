#!/usr/bin/env python3
import json

print(json.dumps({
  "skill": "build-idf",
  "phase": "build",
  "contracts": ["build_output"],
  "combines_with": ["flash-idf", "serial-monitor", "memory-analysis", "static-analysis"]
}, indent=2))
