---
name: embedded-skill-name
description: Replace with a concise trigger description that states what the skill does and when Codex should use it for embedded firmware work.
---

# Embedded Skill Name

Use this skill to perform one focused embedded workflow.

## Applicable Scenarios

State when this skill should be selected and the embedded workflow phases it covers.

## Necessary Inputs

List the minimum project, hardware, tool, artifact, and acceptance-criteria inputs required before execution.

## Automatic Detection

List files, folders, configs, commands, or evidence patterns that indicate this skill applies.

## Execution Steps

Describe the short deterministic procedure an agent should follow.

## Failure Offloading

Name the failures that should be handed to neighboring skills instead of solved here.

## Platform Specifications

Capture OS, probe, toolchain, MCU, vendor SDK, or bus-specific constraints.

## Output Conventions

Name the shared contract or report shape this skill should emit.

## Handover Relationships

Name the skills that should receive this skill's outputs or failures.

## Workflow

1. Detect project, target, tools, and existing conventions.
2. Consume the relevant shared contract from `shared/contracts.md`.
3. Read `shared/safety.md` before any hardware, storage, bus, or instrument state change.
4. Create `safety_preflight` from `shared/contracts.md` before a state-changing command.
5. Execute the smallest reliable command sequence.
6. Capture evidence in a stable artifact path.
7. Classify failures with `shared/failure-taxonomy.md`.

## Output

Return the changed files, commands run, evidence paths, and remaining hardware risks.
