#!/usr/bin/env python3
import json

print(json.dumps({
  "skill": "embedded-linux-development",
  "phase": "implementation-build",
  "contracts": ["build_output"],
  "combines_with": ["code-review-c-cpp", "deploy-embedded-linux", "debug-embedded-linux", "static-analysis", "test-embedded-firmware"]
}, indent=2))
