# Memory Analysis Usage

Use after a build or during fault triage.

Combines best with:

- `build-cmake` or `build-idf` for map and size artifacts.
- `debug-gdb-openocd` or `debug-jlink` for PC/LR/SP correlation.
- `rtos-debug` for stack and heap exhaustion.
- `static-analysis` for code patterns that drive memory risk.

Consumes build/debug evidence and emits analysis notes for CI or review.
