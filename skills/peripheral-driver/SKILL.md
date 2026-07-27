---
name: peripheral-driver
description: Design, implement, or review embedded peripheral drivers for GPIO, UART, SPI, I2C, ADC, DAC, PWM, timers, DMA, interrupts, and low-level MCU peripherals. Use when adding drivers, register-level code, HAL wrappers, tests, or hardware validation hooks.
---

# Peripheral Driver

Use this skill for low-level firmware driver work.

Read [routing notes](references/usage.md) when selecting platform, build, RTOS, or hardware validation skills.

## Applicable Scenarios

Use for GPIO, UART, SPI, I2C, ADC, DAC, PWM, timers, DMA, interrupt handlers, and register/HAL wrapper implementation.

## Necessary Inputs

Require MCU, peripheral instance, pins, clocks, DMA/IRQ settings, ownership model, timeout policy, concurrency context, and validation method.

## Automatic Detection

Look for existing driver folders, HAL/LL/register conventions, device tree or pinmux files, IRQ handlers, DMA config, and board schematics or pin tables.

## Execution Steps

Follow existing driver style, implement initialization/runtime/ISR boundaries, add test seams and observability, build, then hand flashing and active validation to the relevant safety-aware skill. Read `shared/safety.md` and create `safety_preflight` before any direct hardware execution.

## Failure Offloading

Hand STM32-specific HAL/CubeMX details to `stm32-hal-development`, build/link failures to `build-cmake`, runtime logging to `serial-monitor`, RTOS interactions to `rtos-debug`, and external bus validation to protocol skills.

## Platform Specifications

Respect MCU reference manual constraints, cache/DMA coherency, interrupt priority rules, electrical pin capabilities, and project HAL conventions.

## Output Conventions

Return source changes, build result, validation evidence, affected registers/peripherals, and requirement-to-test mapping when available.

## Handover Relationships

Pass implementation changes to `build-cmake`, target validation to flash/debug skills, and bus-facing behavior to `can-debug`, `modbus-debug`, or `visa-debug`.

## Workflow

1. Identify MCU, peripheral instance, pins, clock tree, DMA, interrupt, and power constraints.
2. Read existing project driver patterns before adding a new abstraction.
3. Separate hardware initialization, runtime API, ISR callbacks, and test seams.
4. Add unit tests for pure logic and HIL hooks for hardware behavior.
5. Expose observability through logs, counters, or trace events.
6. Document requirement IDs and validation steps in the test evidence.

## Design Rules

- Keep ISR work minimal.
- Make timeout behavior explicit.
- Validate buffer ownership and DMA cache coherency.
- Validate DMA alignment, lifetime, memory accessibility, and completion/error paths.
- Avoid blocking calls inside high-priority callbacks.
- Use register access width, `volatile`, read-modify-write, write-one-to-clear behavior, and memory barriers according to the MCU reference manual; do not apply generic patterns blindly.
- Make ISR/task/shared-state synchronization and C/C++ object lifetime explicit.
- Prefer project HAL conventions over new abstraction styles.
