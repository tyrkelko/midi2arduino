# Feature Specification: Python MIDI to PROGMEM Converter

**Feature Branch**: `feat/python-midi-converter`
**Created**: 2026-01-09
**Status**: Draft
**Input**: User description: "Define a Python tool that validates MIDI, merges tracks by highest pitch priority, ignores channel 10, and outputs a PROGMEM header for a static Arduino player."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Successful Conversion (Priority: P1)
A user wants to convert a standard MIDI file into an Arduino header file.

**Why this priority**: This is the primary function of the tool and represents the core value proposition.

**Independent Test**: The tool can be run with a known valid MIDI file, and it should produce a syntactically correct `pitches.h` file that, when used with the Arduino player, results in a recognizable melody.

**Acceptance Scenarios**:
1. **Given** a user has a valid MIDI file named `melody.mid`.
2. **When** the user runs `python midi_converter.py melody.mid`.
3. **Then** the system generates a `pitches.h` file in the same directory.
4. **And** the `pitches.h` file contains `PROGMEM` arrays named `notes` and `durations`.
5. **And** the tool prints a success message to the console and exits with code 0.

### User Story 2 - Non-Existent File (Priority: P2)
A user accidentally provides a path to a MIDI file that does not exist.

**Why this priority**: Basic input validation is crucial for a usable and robust command-line tool.

**Independent Test**: The tool can be run with a fictional file path.

**Acceptance Scenarios**:
1. **Given** a user provides a filename `nonexistent.mid` that does not exist.
2. **When** the user runs `python midi_converter.py nonexistent.mid`.
3. **Then** the system prints an error message to stderr indicating the file was not found.
4. **And** the system exits with a non-zero exit code.

### User Story 3 - Invalid File Format (Priority: P2)
A user provides a file that is not a valid MIDI file.

**Why this priority**: Ensures the tool fails gracefully when presented with corrupted or incorrect file types.

**Independent Test**: The tool can be run with a file that has a `.mid` extension but is not a valid MIDI file (e.g., a text file renamed to `.mid`).

**Acceptance Scenarios**:
1. **Given** a user provides a file `invalid.mid` that is not a valid MIDI file.
2. **When** the user runs `python midi_converter.py invalid.mid`.
3. **Then** the system prints an error message to stderr indicating the file is not a valid MIDI.
4. **And** the system exits with a non-zero exit code.

### Edge Cases
- **MIDI with no playable tracks**: If a MIDI file contains only channel 10 tracks or is empty, the script should generate an empty `pitches.h` file and print a warning.
- **Simultaneous notes**: If multiple tracks have notes starting at the exact same time, the note with the highest MIDI pitch value is selected, and others are discarded.
- **Complex time signatures/tempos**: The initial version will assume a constant tempo and 4/4 time signature. Support for changes is not required for MVP.

## Clarifications
### Session 2026-01-09
- Q: When merging notes by highest pitch priority, how is the duration of the merged note determined if other notes overlap with different start/end times? → A: The duration of the highest-pitched note is used, regardless of other notes' end times.

- Q: When merging, how should periods of silence (where no notes are active) be handled? → A: Silence should be recorded as a specific "rest" or "no-note" event with its corresponding duration.


### Functional Requirements
- **FR-001**: The tool MUST accept a single command-line argument: the path to the input MIDI file.
- **FR-002**: The tool MUST validate that the input file path exists.
- **FR-003**: The tool MUST use the `mido` library to parse the MIDI file, handling potential parsing errors gracefully.
- **FR-004**: The tool MUST ignore all MIDI events on channel 10 (percussion).
- **FR-005**: The tool MUST merge all other tracks into a single monophonic melody. The merging strategy is "highest pitch priority": at any given time, the highest active note across all tracks is the one that is recorded. The duration of this recorded highest-pitched note is determined by its own note-on and note-off events, irrespective of other overlapping notes.
- **FR-006**: The tool MUST generate a C++ header file named `pitches.h`.
- **FR-007**: The generated `pitches.h` file MUST define two arrays, `notes` and `durations`, stored in `PROGMEM`.
- **FR-008**: The tool MUST provide clear, user-friendly error messages and exit with a non-zero status code on failure.
- **FR-009**: The tool MUST represent periods of silence (rests) in the `notes` array with a pitch value of 0, while their durations are stored in the `durations` array.

### Key Entities
- **Note Event**: Represents a musical note or a period of silence (rest). A note is characterized by its pitch (MIDI note number, 0-127) and duration (in milliseconds). A rest is characterized by a special pitch value (e.g., 0) and its duration.
- **Track Melody**: A chronological sequence of Note Events derived from a single MIDI track.
- **Merged Melody**: The final monophonic sequence of Note Events after merging all track melodies using the highest pitch priority rule.

## Success Criteria *(mandatory)*

### Measurable Outcomes
- **SC-001**: The generated `pitches.h` file MUST compile without errors when included in the target Arduino project.
- **SC-002**: When the Arduino player is run with the generated header, the melody played must correctly correspond to the highest-pitch notes of the source MIDI file, verifiable by ear.
- **SC-003**: For any invalid input (non-existent file, non-MIDI file), the tool produces zero output files and returns a non-zero exit code 100% of the time.
- **SC-004**: The tool successfully processes a 10,000-note MIDI file in under 5 seconds on a standard desktop machine.
