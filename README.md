# Embedded Firmware Skill Pack

This repository implements a standard embedded firmware skill pack for Codex. It links compiler, linker, debugger, programmer, runtime monitor, and communication bus workflows into a complete closed loop from code generation to hardware verification.

## Layout

```text
skills/
  code-review-c-cpp/
  embedded-linux-development/
  debug-embedded-linux/
  deploy-embedded-linux/
  test-embedded-firmware/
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

The `skills/workflow` module coordinates the loop. Individual modules cover semantic C/C++ review; MCU and embedded Linux development; CMake and ESP-IDF builds; safe OpenOCD, J-Link, IDF, and Linux deployment; MCU and Linux debugging; serial/RTT/SWO monitoring; CAN, Modbus, and VISA/SCPI validation; memory, RTOS, and static analysis; STM32 HAL and peripheral drivers; and host-to-HIL testing.

State-changing hardware workflows require an approved `safety_preflight` from `shared/contracts.md` and share the guardrails in `shared/safety.md`. Evidence passed between phases is versioned and interface-specific.

## Validate

```bash
python scripts/validate_repo.py .
python shared/project_detect.py .
python scripts/em_config.py --print-default
python -m unittest discover -s tests
```

The repository validator checks the restricted frontmatter format, required sections, local links, `agents/openai.yaml`, mandatory safety gates for stateful skills, contract markers, Python syntax, and executable plan metadata. `project_detect.py` only recommends a hardware path after project classification; a detection result never authorizes a hardware action.
