# Static Analysis Usage

Use before hardware testing or when CI quality gates fail.

Combines best with:

- `build-cmake` when `compile_commands.json` is needed.
- `build-idf` for ESP-IDF compile database or warning review.
- `peripheral-driver` for driver safety review.
- `memory-analysis` for static signs of overflow or lifetime issues.

Emits analyzer logs and prioritized findings for CI evidence.
