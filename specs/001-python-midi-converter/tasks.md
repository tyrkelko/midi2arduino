# Tasks: Python MIDI to PROGMEM Converter

**Input**: Design documents from `/specs/001-python-midi-converter/`
**Prerequisites**: plan.md, spec.md, research.md, data-model.md

## Phase 1: Setup

- [X] T001 Create project structure `src/midi_converter` and `tests/`
- [X] T002 Initialize `pytest` configuration in `pytest.ini`
- [X] T003 [P] Create `src/midi_converter/__main__.py` with `argparse` setup
- [X] T004 [P] Create empty `src/midi_converter/converter.py`
- [X] T005 [P] Create `src/midi_converter/constants.py` for MIDI constants

---

## Phase 2: User Story 1 - Successful Conversion (Priority: P1) 🎯 MVP

**Goal**: Convert a valid MIDI file to a `pitches.h` header.
**Independent Test**: Run the script on a valid MIDI and check for a correct `pitches.h` file.

### Tests for User Story 1
- [X] T006 [P] [US1] Create unit test file `tests/unit/test_converter.py`
- [X] T007 [P] [US1] Create integration test file `tests/integration/test_cli.py` with a test for a successful run.

### Implementation for User Story 1

- [X] T008 [US1] Implement MIDI file loading and parsing in `src/midi_converter/converter.py`
- [X] T009 [US1] Implement track merging with highest-pitch priority in `src/midi_converter/converter.py`
- [X] T010 [US1] Implement silence detection and handling in `src/midi_converter/converter.py`
- [X] T011 [US1] Implement `pitches.h` header generation in `src/midi_converter/converter.py`
- [X] T012 [US1] Connect the converter logic to the CLI in `src/midi_converter/__main__.py`

---

## Phase 3: User Story 2 - Non-Existent File (Priority: P2)

**Goal**: Handle non-existent input files gracefully.
**Independent Test**: Run the script with a path to a non-existent file.

### Tests for User Story 2
- [X] T013 [P] [US2] Add integration test for non-existent file to `tests/integration/test_cli.py`

### Implementation for User Story 2

- [X] T014 [US2] Add file existence check in `src/midi_converter/__main__.py`

---

## Phase 4: User Story 3 - Invalid File Format (Priority: P2)

**Goal**: Handle invalid MIDI files gracefully.
**Independent Test**: Run the script with a non-MIDI file.

### Tests for User Story 3
- [X] T015 [P] [US3] Add integration test for invalid MIDI file to `tests/integration/test_cli.py`

### Implementation for User Story 3

- [X] T016 [US3] Add `mido` parsing error handling in `src/midi_converter/converter.py`

---

## Phase 5: Polish & Cross-Cutting Concerns

- [X] T017 [P] Add docstrings to all functions and modules.
- [X] T018 [P] Add type hinting to all functions.
- [X] T019 Run linter and formatter over the entire codebase.
- [X] T020 Validate `quickstart.md` instructions.
