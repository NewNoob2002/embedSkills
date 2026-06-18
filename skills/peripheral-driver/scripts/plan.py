#!/usr/bin/env python3
import json

print(json.dumps({
  "skill": "peripheral-driver",
  "phase": "implementation",
  "contracts": ["build_output", "runtime_monitor", "bus_validation"],
  "combines_with": ["stm32-hal-development", "build-cmake", "serial-monitor", "can-debug", "modbus-debug", "visa-debug", "rtos-debug"]
}, indent=2))
