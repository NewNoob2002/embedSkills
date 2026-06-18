#!/usr/bin/env python3
import json

print(json.dumps({
  "skill": "workflow",
  "phase": "orchestration",
  "contracts": ["release_evidence"],
  "combines_with": ["build-cmake", "build-idf", "flash-openocd", "flash-jlink", "flash-idf", "debug-gdb-openocd", "debug-jlink", "serial-monitor", "modbus-debug", "can-debug", "visa-debug", "memory-analysis", "rtos-debug", "static-analysis"]
}, indent=2))
