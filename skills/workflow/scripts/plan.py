#!/usr/bin/env python3
import json

print(json.dumps({
  "skill": "workflow",
  "phase": "orchestration",
  "contracts": ["release_evidence"],
  "combines_with": ["code-review-c-cpp", "build-cmake", "build-idf", "embedded-linux-development", "flash-openocd", "flash-jlink", "flash-idf", "deploy-embedded-linux", "debug-gdb-openocd", "debug-jlink", "debug-embedded-linux", "serial-monitor", "modbus-debug", "can-debug", "visa-debug", "memory-analysis", "rtos-debug", "static-analysis", "test-embedded-firmware"]
}, indent=2))
