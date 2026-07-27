---
name: workflow
description: Orchestrate the complete MCU and embedded Linux engineering loop across requirements, C/C++ review and development, CMake/ESP-IDF/Linux builds, safe flashing or deployment, GDB and Linux debugging, runtime monitoring, bus validation, automated tests/HIL, and CI/CD evidence. Use when a task spans multiple embedded lifecycle phases or needs traceable coordination between focused skills.
---

# Workflow

Use this skill as the top-level coordinator for embedded firmware work.

Read [routing notes](references/usage.md) when selecting and ordering focused skills.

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
3. Review C/C++ with `code-review-c-cpp` and build with `build-cmake`, `build-idf`, or `embedded-linux-development`.
4. Before every state-changing action, read `shared/safety.md`, create an approved `safety_preflight`, and record target identity, bounds, and recovery path.
5. Flash/deploy with `flash-openocd`, `flash-idf`, `flash-jlink`, or `deploy-embedded-linux` only after that gate.
6. Debug with `debug-gdb-openocd`, `debug-jlink`, or `debug-embedded-linux` when needed; do not infer permission to reset or halt.
7. Monitor runtime with `serial-monitor` and validate buses with `modbus-debug`, `can-debug`, or `visa-debug` only within the preflight scope.
8. Analyze memory, RTOS state, and static checks when relevant.
9. Run `test-embedded-firmware` at the lowest sufficient level and include HIL when hardware behavior matters.
10. Store evidence using `shared/contracts.md`, including every state-change preflight.

## Decision Guide

- Use CMake for generic Cortex-M, vendor SDK, Zephyr-like, or custom projects.
- Use IDF skills for ESP-IDF projects.
- Use embedded Linux skills for Yocto, Buildroot, kernel/DTB, target services, images, or remote Linux diagnosis.
- Use J-Link skills when the project requires SEGGER tooling or RTT-first workflows.
- Use OpenOCD skills when the project already has OpenOCD configs or ST-Link/CMSIS-DAP probes.

## Completion Criteria

The task is complete when the change is traceable from requirement and review through reproducible artifact, verified deployment, runtime/protocol evidence, and test result. Do not claim hardware verification when no target was available; state the residual risk.
