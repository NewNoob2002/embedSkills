#!/usr/bin/env python3
import json

print(json.dumps({
  "skill": "debug-gdb-openocd",
  "phase": "debug",
  "contracts": ["debug_session"],
  "combines_with": ["flash-openocd", "memory-analysis", "rtos-debug", "serial-monitor"]
}, indent=2))
