#!/usr/bin/env python3
import json

print(json.dumps({
  "skill": "code-review-c-cpp",
  "phase": "review",
  "contracts": ["review_result"],
  "combines_with": ["static-analysis", "memory-analysis", "rtos-debug", "peripheral-driver", "embedded-linux-development", "test-embedded-firmware"]
}, indent=2))
