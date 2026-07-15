---
name: rtos-debug
description: Debug RTOS-based embedded firmware, including FreeRTOS, ThreadX, Zephyr, CMSIS-RTOS, tasks, stacks, queues, timers, scheduler state, priority inversion, deadlocks, and ISR-to-task interactions.
---

# RTOS Debug

Use this skill for scheduler and concurrency issues.

Read [routing notes](references/usage.md) when correlating debugger, runtime, memory, and driver evidence.

## Applicable Scenarios

Use for FreeRTOS, ThreadX, Zephyr, CMSIS-RTOS, task stalls, stack overflow, priority inversion, deadlocks, queues, timers, and ISR-to-task failures.

## Necessary Inputs

Require RTOS name/version, debug symbols, task list or debugger access, tick rate, heap scheme, interrupt priorities, and symptoms or failing scenario.

## Automatic Detection

Look for RTOS config headers, task APIs, scheduler startup, queue/semaphore usage, trace hooks, stack overflow hooks, and debug plugin support.

## Execution Steps

Capture tasks, priorities, states, stack high-water marks, queues, mutexes, timers, heap state, ISR priorities, and correlate with logs or fault traces.

## Failure Offloading

Hand raw target inspection to debug skills, stack/heap sizing to `memory-analysis`, ISR/driver fixes to `peripheral-driver`, and runtime log capture to `serial-monitor`.

## Platform Specifications

RTOS APIs and debug plugins differ. Cortex-M interrupt priority rules are especially important when ISRs call RTOS APIs.

## Output Conventions

Return scheduler diagnosis with task table, blocked resources, stack/heap risks, offending priorities, evidence paths, and recommended fix owner.

## Handover Relationships

Pass source fixes to `peripheral-driver` or project code, memory sizing to `memory-analysis`, and full evidence back to `workflow`.

## Workflow

1. Identify RTOS, version, tick rate, heap scheme, and debug plugins.
2. Capture task list, priorities, stack high-water marks, and blocked states.
3. Inspect queues, mutexes, semaphores, timers, and event groups.
4. Check ISR priorities against RTOS API rules.
5. Validate watchdog, idle task, and timer service task behavior.
6. Preserve debugger transcript and runtime logs.

## Common Failure Patterns

- Stack overflow.
- Priority inversion.
- Blocking in ISR or callback context.
- Heap exhaustion.
- Deadlock from lock ordering.
- Missed notification or queue send failure.
