#!/usr/bin/env python3
import json

print(json.dumps({
  "skill": "stm32-hal-development",
  "phase": "implementation",
  "contracts": ["build_output", "deployment_result", "debug_session"],
  "combines_with": ["peripheral-driver", "build-cmake", "flash-openocd", "flash-jlink", "debug-gdb-openocd", "debug-jlink", "memory-analysis"]
}, indent=2))
