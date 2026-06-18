#!/usr/bin/env python3
import json

print(json.dumps({
  "skill": "debug-jlink",
  "phase": "debug",
  "contracts": ["debug_session", "runtime_monitor"],
  "combines_with": ["flash-jlink", "serial-monitor", "memory-analysis", "rtos-debug"]
}, indent=2))
