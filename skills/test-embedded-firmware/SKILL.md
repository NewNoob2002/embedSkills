---
name: test-embedded-firmware
description: Design, run, and review tests for embedded C/C++ firmware and embedded Linux software across host unit, target unit, integration, simulator, hardware-in-the-loop, regression, fault-injection, and coverage workflows. Use when adding tests, reproducing defects, validating drivers/protocols, building CI gates, checking requirements, or deciding whether firmware and hardware evidence is sufficient for release.
---

# Test Embedded Firmware

Build the smallest deterministic test that represents the real target contract, then preserve reproducible evidence.

Read [test-level routing](references/usage.md) before choosing host, target, integration, simulator, or HIL coverage.

## Applicable Scenarios

Use for host/target unit tests, integration tests, simulators, HIL, regression suites, protocol conformance, fault injection, coverage, and release gates.

## Necessary Inputs

Require requirement or defect, test level, target/environment, fixtures and hardware resources, setup/cleanup, stimulus, oracle, tolerances/timing, repetitions, timeout, and artifact/log paths.

## Automatic Detection

Look for CTest, Unity/Ceedling, CppUTest, GoogleTest, Catch2, pytest, Twister, PlatformIO tests, vendor runners, simulators, HIL configs, fixtures, coverage configs, and CI jobs.

## Execution Steps

1. Map each test to a requirement, invariant, risk, or reproduced defect.
2. Choose the lowest useful level: pure host logic, target unit, integration, simulator, or HIL.
3. Control randomness, clocks, timeouts, hardware identity, firmware revision, power/reset state, bus state, and fixture ownership.
4. Use fakes at hardware boundaries without testing the fake's assumptions as if they proved real hardware behavior.
5. Capture setup, exact command, target/tool versions, raw output, counts, timing, and cleanup.
6. For HIL, start passive monitors before stimulus, bound every wait, restore safe state, and retain failure evidence before retry/reset.
7. Run regression and relevant static/sanitizer/coverage checks where target semantics remain representative.
8. Distinguish product failures, test defects, flaky/infra failures, and unavailable hardware.

## Failure Offloading

Hand build failures to the appropriate build/development skill, target crashes to MCU/Linux debug skills, protocol failures to CAN/Modbus skills, instrumentation to `visa-debug`, and code findings to `code-review-c-cpp`.

## Platform Specifications

Host tests do not prove target ABI, alignment, timing, peripheral, cache, interrupt, or RTOS behavior. Target/HIL tests require exclusive resource locking, stable board/probe identity, safe electrical limits, and OS-specific device handling. Read `shared/safety.md` and create `safety_preflight` before hardware stimulus.

## Output Conventions

Emit `test_result` from `shared/contracts.md` for each level/suite with source and artifact revisions, command, target identity, pass/fail/skip counts, logs, coverage, timing, requirements, and classified failures.

## Handover Relationships

Pass defects to `code-review-c-cpp` or the owning implementation skill, runtime evidence to monitor/debug skills, and verified results to `workflow` release evidence.

## Quality Bar

- A retry cannot silently convert a failure into a pass; report attempts and flakiness.
- A timeout must fail with captured state, not hang indefinitely.
- Coverage is evidence of execution, not evidence of correct assertions.
- Mocks must enforce the real API contract and must not hide ordering, ownership, or error-path bugs.
- Destructive, actuator, power, network, or bus stimuli require explicit bounds and cleanup.
