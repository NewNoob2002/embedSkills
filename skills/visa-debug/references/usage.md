# VISA Debug Usage

Use when a test requires power supplies, oscilloscopes, DMMs, signal generators, or loads.

Combines best with:

- `workflow` for HIL orchestration.
- `serial-monitor` to correlate measurements with firmware logs.
- `modbus-debug` or `can-debug` when instruments stimulate protocol tests.
- `peripheral-driver` for validating analog, PWM, ADC, or timing peripherals.

Emits the bus validation contract when instrument traffic is part of validation evidence.
