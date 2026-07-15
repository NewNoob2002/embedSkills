#!/usr/bin/env python3
import json

print(json.dumps({
  "skill": "deploy-embedded-linux",
  "phase": "deploy",
  "contracts": ["deployment_result", "runtime_monitor"],
  "combines_with": ["embedded-linux-development", "debug-embedded-linux", "test-embedded-firmware", "visa-debug", "workflow"]
}, indent=2))
