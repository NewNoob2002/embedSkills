# Embedded Firmware Skill Pack

This repository implements a standard embedded firmware skill pack for Codex. It links compiler, linker, debugger, programmer, runtime monitor, and communication bus workflows into a complete closed loop from code generation to hardware verification.

## Layout

```text
skills/
  build-cmake/
  flash-openocd/
  debug-gdb-openocd/
  serial-monitor/
  modbus-debug/
  can-debug/
  visa-debug/
  peripheral-driver/
  stm32-hal-development/
  workflow/
  build-idf/
  flash-idf/
  flash-jlink/
  debug-jlink/
  memory-analysis/
  rtos-debug/
  static-analysis/
shared/
  contracts.md
  failure-taxonomy.md
  platform-compatibility.md
  project_detect.py
  references/
templates/
  skill-template/
scripts/
  install.py
  validate_repo.py
  em_config.py
```

## Closed Loop

```mermaid
flowchart TD
    A["Requirements and design"] --> B["Code generation or source edits"]
    B --> C["Build and link"]
    C --> D["Flash and verify"]
    D --> E["Debug"]
    E --> F["Runtime monitoring"]
    F --> G["Protocol and bus validation"]
    G --> H["HIL, tests, and evidence"]
    H --> A
```

The `skills/workflow` module coordinates the loop. Individual skill modules handle CMake, ESP-IDF, OpenOCD, J-Link, GDB, serial/RTT/SWO monitoring, CAN, Modbus, VISA/SCPI, memory analysis, RTOS debugging, static analysis, STM32 HAL work, and peripheral driver development.

## Validate

```bash
python scripts/validate_repo.py .
python shared/project_detect.py .
python scripts/em_config.py --print-default
```
