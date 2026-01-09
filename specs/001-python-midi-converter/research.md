# Research: Python MIDI to PROGMEM Converter

## Decisions

### Python MIDI Library
- **Decision**: Use the `mido` library.
- **Rationale**: The project constitution specifies `mido`. It is a well-maintained and popular library for MIDI processing in Python, providing a straightforward interface for reading and parsing MIDI files.
- **Alternatives considered**: `music21`, `pretty_midi`. These are more powerful but also more complex, and their advanced features are not necessary for this project.

### Command-Line Argument Parsing
- **Decision**: Use the `argparse` library.
- **Rationale**: The constitution specifies `argparse`. It is part of the Python standard library and is the standard way to create command-line interfaces in Python.
- **Alternatives considered**: `click`, `typer`. These are excellent third-party libraries but are not necessary for the simple single-argument CLI required by this tool.

### Testing Framework
- **Decision**: Use `pytest`.
- **Rationale**: `pytest` is the de-facto standard for testing in Python, offering a simple and powerful way to write and run tests.
- **Alternatives considered**: `unittest`. `unittest` is part of the standard library but is more verbose and less flexible than `pytest`.
