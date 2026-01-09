# Quickstart: Python MIDI to PROGMEM Converter

## Prerequisites
- Python 3.12+
- `mido` library (`pip install mido`)

## Usage
1.  Place your MIDI file (e.g., `melody.mid`) in the root of the project.
2.  Run the converter from the command line:
    ```bash
    python -m src.midi_converter melody.mid
    ```
3.  A `pitches.h` file will be generated in the same directory.
4.  Copy the contents of `pitches.h` into your Arduino sketch or include the file.

## Arduino Integration
The generated `pitches.h` file is designed to be used with a simple Arduino player sketch that reads from `PROGMEM`. An example player sketch will be provided in the repository.
