---
name: static-analysis
description: Run and interpret static analysis for embedded C, C++, or Rust firmware. Use for clang-tidy, cppcheck, compiler warnings, MISRA-style checks, include analysis, dead code, undefined behavior risks, and CI quality gates.
---

# Static Analysis

Use this skill for pre-hardware tool-driven quality gates. If the user asks only for analysis or review, report findings without editing files.

Read [routing notes](references/usage.md) when combining analyzers with builds, semantic review, or memory analysis.

## Applicable Scenarios

Use for compiler warnings, clang-tidy, cppcheck, MISRA-style checks, include analysis, dead code, undefined behavior risks, and CI quality gates.

## Necessary Inputs

Require analyzer tool, config file if any, compile database or build command, target scope, suppression policy, and severity threshold.

## Automatic Detection

Look for `compile_commands.json`, `.clang-tidy`, `cppcheck` configs, CI analyzer jobs, compiler warning flags, `Cargo.toml`, and existing suppressions.

## Execution Steps

Use existing analyzer configuration, generate compile commands if needed, run scoped checks, triage findings, fix actionable issues, and preserve analyzer output.

## Failure Offloading

Hand compile database generation to `build-cmake` or `build-idf`, semantic review to `code-review-c-cpp`, memory-specific findings to `memory-analysis`, driver defects to `peripheral-driver`, and CI aggregation to `workflow`.

## Platform Specifications

Analyzer behavior depends on compiler flags, include paths, target defines, and host paths. Avoid broad new rules unless requested.

## Output Conventions

Return findings ordered by severity with file/line references, applied fixes, suppressed false positives, analyzer command, and evidence log path.

## Handover Relationships

Pass build prerequisites to build skills, source-level reasoning to `code-review-c-cpp`, requested fixes to implementation skills, and quality-gate evidence to `workflow`.

## Workflow

1. Prefer the project's existing analyzer configuration.
2. Generate or locate `compile_commands.json` for C/C++ tools.
3. Run targeted checks first when the change is small.
4. Classify findings by safety impact, runtime risk, and false-positive likelihood.
5. Fix actionable findings without broad refactors only when fixes are requested; otherwise report them.
6. Store analyzer output as CI evidence.

## Tools

Common tools include compiler warnings, clang-tidy, cppcheck, include-what-you-use, CodeQL, cargo clippy, and vendor MISRA checkers.
