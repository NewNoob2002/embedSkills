#!/usr/bin/env python3
import json

print(json.dumps({
  "skill": "build-cmake",
  "phase": "build",
  "contracts": ["build_output"],
  "combines_with": ["flash-openocd", "flash-jlink", "debug-gdb-openocd", "debug-jlink", "memory-analysis", "static-analysis"]
}, indent=2))
