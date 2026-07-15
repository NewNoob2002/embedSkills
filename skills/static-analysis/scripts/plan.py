#!/usr/bin/env python3
import json

print(json.dumps({
  "skill": "static-analysis",
  "phase": "analysis",
  "contracts": ["build_output"],
  "combines_with": ["code-review-c-cpp", "build-cmake", "build-idf", "peripheral-driver", "memory-analysis"]
}, indent=2))
