---
name: workflow
description: Orchestrate the complete embedded firmware closed loop across requirements, code generation, CMake or IDF build, flashing, GDB debugging, runtime monitoring, bus validation, HIL testing, and CI/CD artifact evidence.
---

# Workflow

Use this skill as the top-level coordinator for embedded firmware work.

## Applicable Scenarios

Use when a task spans multiple embedded phases: requirements, code generation, build, flash, debug, monitor, protocol validation, HIL, CI, or release evidence.

## Necessary Inputs

Require user objective, project root, target hardware if known, available probes/instruments, expected acceptance criteria, and constraints on running hardware tools.

## Automatic Detection

Run or reason from `shared/project_detect.py`, inspect build files, probe configs, monitor scripts, protocol assets, CI YAML, and existing artifact paths.

## Execution Steps

Select applicable skills, execute them in lifecycle order, preserve contracts between stages, classify failures, and aggregate evidence into release or task results.

## Failure Offloading

Delegate phase-specific failures to the narrowest skill: build, flash, debug, monitor, bus, memory, RTOS, static analysis, STM32, or peripheral driver.

## Platform Specifications

Account for OS-specific ports, USB permissions, probe drivers, CI hardware locking, and vendor tool availability before choosing a path.

## Output Conventions

Aggregate `release_evidence` from `shared/contracts.md`, including build, deployment, debug, runtime, bus, test, and requirement links.

## Handover Relationships

Coordinate all other skills and hand the final evidence package back to the user or CI/CD pipeline.

## Closed Loop

1. Requirements and design.
2. Code generation or source edits.
3. Build with `build-cmake` or `build-idf`.
4. Flash with `flash-openocd`, `flash-idf`, or `flash-jlink`.
5. Debug with `debug-gdb-openocd` or `debug-jlink` when needed.
6. Monitor runtime with `serial-monitor`.
7. Validate buses with `modbus-debug`, `can-debug`, or `visa-debug`.
8. Analyze memory, RTOS state, and static checks when relevant.
9. Store evidence using `shared/contracts.md`.

## Decision Guide

- Use CMake for generic Cortex-M, vendor SDK, Zephyr-like, or custom projects.
- Use IDF skills for ESP-IDF projects.
- Use J-Link skills when the project requires SEGGER tooling or RTT-first workflows.
- Use OpenOCD skills when the project already has OpenOCD configs or ST-Link/CMSIS-DAP probes.

## Completion Criteria

The task is complete when the firmware image is traceable from source and requirement through build artifact, programmed hardware, runtime evidence, protocol evidence, and test result.
