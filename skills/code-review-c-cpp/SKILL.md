---
name: code-review-c-cpp
description: Review embedded and systems C or C++ changes for correctness, undefined behavior, memory safety, concurrency, ISR/RTOS interactions, portability, API contracts, security, and test adequacy. Use for pull-request review, patch review, defect hunting, safety-focused review, or pre-merge assessment of MCU firmware, drivers, bootloaders, and embedded Linux native code; use static-analysis separately for tool-driven checks.
---

# Code Review C/C++

Perform an evidence-based semantic review. When the user asks only for review, report findings without editing files.

Read [review routing](references/usage.md) when selecting scope and target-specific depth.

## Applicable Scenarios

Use for C/C++ patches, pull requests, risky modules, driver or protocol code, concurrency changes, and release-readiness review.

## Necessary Inputs

Require the change scope or baseline, target/compiler, language standard, MCU/OS/RTOS context, build flags, relevant interfaces, and intended behavior. State missing context that changes confidence.

## Automatic Detection

Inspect diffs, `compile_commands.json`, build files, linker scripts, HAL/RTOS APIs, public headers, tests, analyzer configs, and recent call sites. Use exact target defines rather than host assumptions.

## Execution Steps

1. Read the full changed functions plus callers, callees, data definitions, and tests.
2. Reconstruct invariants, ownership, lifetime, units, ranges, error paths, and concurrency contexts.
3. Check correctness before style; trace failure and cleanup paths.
4. Check C/C++ undefined behavior, integer conversions, bounds, aliasing, alignment, object lifetime, and initialization.
5. Check ISR/task/thread synchronization, atomicity, volatile use, memory ordering, blocking, and reentrancy.
6. Check hardware semantics such as W1C registers, read side effects, DMA/cache coherency, timeouts, and clock/reset order.
7. Check API/ABI compatibility, target portability, security boundaries, and test coverage.
8. Run scoped build/tests/analyzers when authorized and available; do not claim a defect from tool output without source evidence.

## Failure Offloading

Hand analyzer execution to `static-analysis`, memory-layout questions to `memory-analysis`, RTOS state to `rtos-debug`, implementation to `peripheral-driver` or `embedded-linux-development`, and tests to `test-embedded-firmware`.

## Platform Specifications

Account for compiler extensions, data model, endianness, alignment, FPU/ABI, exception/RTTI policy, freestanding vs hosted implementation, libc, kernel/user boundary, and the exact C/C++ standard.

## Output Conventions

Emit `review_result` from `shared/contracts.md`. Order findings by severity. Each finding must identify a tight file/line location, concrete failure scenario, impact, and smallest safe fix. Separate confirmed defects from questions and residual risks.

## Handover Relationships

Pass fixes to the owning development skill, verification needs to build/test skills, and hardware-only hypotheses to debug/monitor skills.

## Review Bar

- Do not report formatting preferences as defects.
- Do not assume `volatile` provides atomicity or inter-thread synchronization.
- Do not assume signed overflow, oversized shifts, unaligned access, aliasing violations, or lifetime violations are benign because they worked in one build.
- Treat unchecked lengths, externally controlled indices, format strings, integer truncation, and privilege boundaries as security-relevant.
- Verify generated code and vendored code ownership before recommending edits.
