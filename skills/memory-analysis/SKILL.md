---
name: memory-analysis
description: Analyze embedded firmware memory usage, linker maps, stack, heap, section placement, RAM/flash overflow, fragmentation, and runtime memory faults. Use when reviewing .map files, size reports, linker scripts, or memory-related crashes.
---

# Memory Analysis

Use this skill to understand static and runtime memory behavior.

Read [routing notes](references/usage.md) when selecting build, fault, RTOS, or regression evidence.

## Applicable Scenarios

Use for map-file review, flash/RAM growth, section overflow, stack/heap issues, linker scripts, memory faults, and release size regressions.

## Necessary Inputs

Require ELF/AXF, map file, size report, linker script or scatter file, target memory map, and fault registers or addresses when debugging runtime faults.

## Automatic Detection

Look for `.map`, `.elf`, `.axf`, linker scripts, size reports, `Memory Configuration`, section tables, and debug transcripts with PC/LR/SP values.

## Execution Steps

Inspect static sizes, compare against memory regions, identify largest symbols/objects, validate section placement, correlate crash addresses, and summarize risks.

## Failure Offloading

Hand build artifact generation to `build-cmake` or `build-idf`, live fault capture to debug skills, RTOS stack/heap context to `rtos-debug`, and source-level fixes to `peripheral-driver` when driver-owned.

## Platform Specifications

Map formats differ by GCC, Clang/LLD, IAR, Keil/ARMCC, and ESP-IDF. Interpret memory regions according to the exact linker script and MCU.

## Output Conventions

Return a memory report with flash/RAM totals, growth drivers, suspicious symbols, section placement notes, fault correlations, and recommended next handoff.

## Handover Relationships

Pass actionable source fixes to implementation skills, runtime evidence needs to debug skills, and release-size results to `workflow`.

## Workflow

1. Read ELF size and linker map.
2. Compare flash/RAM usage with target limits.
3. Identify largest objects, sections, archives, and unexpected pulls.
4. Check stack and heap configuration.
5. Inspect linker script memory regions and section placement.
6. For runtime faults, correlate PC/LR/SP with map symbols and fault registers.

## Evidence

Store size report, map summary, suspicious symbols, and recommended changes. For regressions, compare against the previous release artifact.
