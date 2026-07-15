#!/usr/bin/env python3
import json

print(json.dumps({
  "skill": "test-embedded-firmware",
  "phase": "test",
  "contracts": ["test_result"],
  "combines_with": ["code-review-c-cpp", "build-cmake", "build-idf", "embedded-linux-development", "serial-monitor", "can-debug", "modbus-debug", "visa-debug", "workflow"]
}, indent=2))
