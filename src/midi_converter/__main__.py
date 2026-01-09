"""
Command-line interface for the MIDI to PROGMEM converter.
"""

import argparse
import os
from .converter import convert_midi_to_progmem


def main() -> None:
    """
    Parses command-line arguments and runs the MIDI conversion.
    """
    parser = argparse.ArgumentParser(
        description="Convert MIDI files to Arduino PROGMEM header."
    )
    parser.add_argument("midi_file", help="The path to the input MIDI file.")
    args = parser.parse_args()

    if not os.path.exists(args.midi_file):
        print(f"Error: File not found: {args.midi_file}")
        exit(1)

    try:
        header_content = convert_midi_to_progmem(args.midi_file)
        output_path = os.path.join("include", "avr", "pitches.h")
        with open(output_path, "w") as f:
            f.write(header_content)
        print(f"Successfully converted {args.midi_file} to {output_path}")
    except ValueError as e:
        print(f"Error: {e}")
        exit(1)


if __name__ == "__main__":
    main()
