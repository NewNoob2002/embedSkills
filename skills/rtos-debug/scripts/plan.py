#!/usr/bin/env python3
import json

print(json.dumps({
  "skill": "rtos-debug",
  "phase": "debug",
  "contracts": ["debug_session", "runtime_monitor"],
  "combines_with": ["debug-gdb-openocd", "debug-jlink", "serial-monitor", "memory-analysis", "peripheral-driver"]
}, indent=2))
