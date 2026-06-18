#!/usr/bin/env python3
import json

print(json.dumps({
  "skill": "memory-analysis",
  "phase": "analysis",
  "contracts": ["build_output", "debug_session"],
  "combines_with": ["build-cmake", "build-idf", "debug-gdb-openocd", "debug-jlink", "rtos-debug", "static-analysis"]
}, indent=2))
