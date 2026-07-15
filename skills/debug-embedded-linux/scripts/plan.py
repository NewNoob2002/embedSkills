#!/usr/bin/env python3
import json

print(json.dumps({
  "skill": "debug-embedded-linux",
  "phase": "debug",
  "contracts": ["debug_session"],
  "combines_with": ["embedded-linux-development", "deploy-embedded-linux", "code-review-c-cpp", "test-embedded-firmware"]
}, indent=2))
