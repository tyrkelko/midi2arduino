# Implementation Plan: Python MIDI to PROGMEM Converter

**Branch**: `001-python-midi-converter` | **Date**: 2026-01-09 | **Spec**: [./spec.md](./spec.md)
**Input**: Feature specification from `/specs/[###-feature-name]/spec.md`

**Note**: This template is filled in by the `/speckit.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

This plan outlines the development of a Python-based command-line tool to convert MIDI files into a C++ header file (`pitches.h`) for use in an Arduino-based synthesizer. The tool will validate MIDI files, merge tracks using a highest-pitch-priority algorithm, and format the output for efficient storage in Arduino's program memory (`PROGMEM`).

## Technical Context

<!--
  ACTION REQUIRED: Replace the content in this section with the technical details
  for the project. The structure here is presented in advisory capacity to guide
  the iteration process.
-->

## Technical Context

**Language/Version**: Python 3.12+
**Primary Dependencies**: `mido`, `argparse`
**Storage**: N/A (file in, file out)
**Testing**: `pytest`
**Target Platform**: Arduino (Uno/Nano/ESP32)
**Project Type**: single
**Performance Goals**: Process a 10,000-note MIDI file in under 5 seconds.
**Constraints**: Output must be a valid C++ header using `PROGMEM`.
**Scale/Scope**: CLI tool for individual MIDI file conversion.

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- **[PASS]** All code documentation, comments, and commit messages MUST be in English.
- **[PASS]** The system is split into a **Python-based Generator** and a **Static C++ Player**.
- **[PASS]** The generated `pitches.h` is the only bridge between the Python script and the Arduino code.
- **[PASS]** Compatible with Visual Studio (Python 3.12+) and Arduino IDE/PlatformIO (C++).
- **[PASS]** `mido` for MIDI processing, `argparse` for CLI.
- **[PASS]** Standard Arduino (Uno/Nano/ESP32) using the `tone()` function.
- **[PASS]** The script must verify if the file exists and is a valid MIDI format.
- **[PASS]** Ignore MIDI Channel 10 (Percussion).
- **[PASS]** Default to merging all tracks into a single melody sequence.
- **[PASS]** Generate a C++ header file (`pitches.h`) containing `PROGMEM` arrays.
- **[PASS]** The `.ino` file should be logic-only.
- **[PASS]** Must use `pgm_read_word` (or equivalent).
- **[PASS]** Use clear, descriptive variable names.
- **[PASS]** Follow PEP 8 for Python and Arduino/C++ style guides for C code.

## Project Structure

### Documentation (this feature)

```text
specs/[###-feature]/
├── plan.md              # This file (/speckit.plan command output)
├── research.md          # Phase 0 output (/speckit.plan command)
├── data-model.md        # Phase 1 output (/speckit.plan command)
├── quickstart.md        # Phase 1 output (/speckit.plan command)
├── contracts/           # Phase 1 output (/speckit.plan command)
└── tasks.md             # Phase 2 output (/speckit.tasks command - NOT created by /speckit.plan)
```

### Source Code (repository root)
```text
# Option 1: Single project (DEFAULT)
src/
└── midi_converter/
    ├── __main__.py
    ├── converter.py
    └── constants.py

tests/
├── integration/
│   └── test_cli.py
└── unit/
    └── test_converter.py
```

**Structure Decision**: A single project structure is sufficient for this CLI tool. The main logic will be in `converter.py`, with the CLI entry point in `__main__.py`. Unit tests will cover the conversion logic, and integration tests will cover the CLI interaction.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| [e.g., 4th project] | [current need] | [why 3 projects insufficient] |
| [e.g., Repository pattern] | [specific problem] | [why direct DB access insufficient] |
