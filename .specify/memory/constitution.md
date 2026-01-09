<!--
Sync Impact Report:
- Version change: None -> 1.0.0
- List of modified principles: N/A (initial creation)
- Added sections: Core Principles, Technical Stack, Python Logic & Validation, Arduino Logic, Coding Standards, Governance
- Removed sections: N/A
- Templates requiring updates:
    - `.specify/templates/plan-template.md` (✅ updated)
    - `.specify/templates/spec-template.md` (✅ updated)
    - `.specify/templates/tasks-template.md` (✅ updated)
- Follow-up TODOs: None
-->

# midi2arduino Constitution

This document defines the immutable principles and technical constraints for the midi2arduino project. All AI-generated code, documentation, and plans must adhere to these rules.

## 1. Core Principles

- **Documentation Language:** All code documentation, comments, and commit messages MUST be in English.
- **Architectural Pattern:** Spec-Driven Development (SDD). The system is split into a **Python-based Generator** and a **Static C++ Player**.
- **Source of Truth:** The generated `pitches.h` is the only bridge between the Python script and the Arduino code.

## 2. Technical Stack

- **Environment:** Compatible with Visual Studio (Python 3.12+) and Arduino IDE/PlatformIO (C++).
- **Python Dependencies:** `mido` for MIDI processing, `argparse` for CLI.
- **Arduino Hardware:** Standard Arduino (Uno/Nano/ESP32) using the `tone()` function.

## 3. Python Logic & Validation

- **Input Validation:** The script must verify if the file exists and is a valid MIDI format. If invalid, it must exit with a clear usage message and non-zero exit code.
- **Track Handling:**
    - Ignore MIDI Channel 10 (Percussion) to avoid tonal noise.
    - Default to merging all tracks into a single melody sequence.
- **Output:** Generate a C++ header file (`pitches.h`) containing `PROGMEM` arrays to conserve Arduino SRAM.

## 4. Arduino Logic

- **Static Code:** The `.ino` file should be logic-only, designed to iterate through the arrays defined in the header.
- **Memory Management:** Must use `pgm_read_word` (or equivalent) to access data from Flash memory.

## 5. Coding Standards

- Use clear, descriptive variable names.
- Follow PEP 8 for Python and Arduino/C++ style guides for C code.

## Governance

This constitution is the single source of truth for project-level technical decisions. All development, code reviews, and automated tooling must enforce these principles. Amendments to this document require a new version to be ratified and dated.

**Version**: 1.0.0 | **Ratified**: 2026-01-09 | **Last Amended**: 2026-01-09