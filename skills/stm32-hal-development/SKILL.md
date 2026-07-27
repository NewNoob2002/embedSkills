---
name: stm32-hal-development
description: Develop STM32 firmware using STM32 HAL, LL, CubeMX-generated code, CMake, OpenOCD, ST-Link, UART, timers, DMA, interrupts, and peripheral initialization. Use when adding STM32 HAL modules, fixing CubeMX integration, or validating STM32 board firmware.
---

# STM32 HAL Development

Use this skill for STM32 HAL and LL firmware tasks.

Read [routing notes](references/usage.md) when combining CubeMX/HAL work with drivers, builds, flash, or debug.

## Applicable Scenarios

Use for STM32 HAL/LL, CubeMX-generated projects, clock tree, pinmux, DMA, NVIC, linker scripts, startup files, and board bring-up.

## Necessary Inputs

Require STM32 part number, board, HAL/CubeMX version if known, `.ioc` file when available, clock source, pin assignments, and target peripheral behavior.

## Automatic Detection

Look for `.ioc`, `Drivers/STM32*_HAL_Driver`, `Core/Src`, `stm32*_hal_conf.h`, startup assembly, linker scripts, and CubeMX user-code markers.

## Execution Steps

Preserve generated-code boundaries, validate clock/pin/DMA/NVIC settings, implement changes in project modules or user sections, build, then hand flash and active validation to the relevant safety-aware skill. Read `shared/safety.md` and create `safety_preflight` before any direct hardware execution.

## Failure Offloading

Hand generic driver API design to `peripheral-driver`, build/link issues to `build-cmake`, flash/debug to OpenOCD or J-Link skills, and memory region issues to `memory-analysis`.

## Platform Specifications

STM32 families differ in clock trees, DMA muxing, alternate functions, cache behavior, dual-bank flash, and HAL callback semantics.

## Output Conventions

Report changed generated/user files, clock/pin/peripheral assumptions, build artifacts, flash/debug evidence, and validation results.

## Handover Relationships

Pass firmware artifacts to `build-cmake`, hardware execution to flash/debug skills, and peripheral validation to `serial-monitor`, `can-debug`, `modbus-debug`, or `visa-debug`.

## Workflow

1. Identify STM32 family, exact part number, board, clock tree, and HAL version.
2. Preserve user code blocks in CubeMX-generated files.
3. Keep board-specific pin and clock setup near existing project conventions.
4. Use HAL callbacks carefully; route work into project modules when possible.
5. Validate linker script flash/RAM sizes against the exact MCU.
6. Build, then use the matching flash/monitor skill with an approved preflight to validate the changed peripheral.

## Common Checks

- `SystemClock_Config` matches oscillator hardware.
- NVIC priorities are compatible with RTOS rules.
- DMA streams/channels do not collide.
- Peripheral clocks are enabled before use.
- GPIO alternate functions match the datasheet.
