"""
Core MIDI conversion logic.
"""

import mido
from .constants import PERCUSSION_CHANNEL


def convert_midi_to_progmem(midi_file_path: str) -> str:
    """
    Loads a MIDI file, processes it, and returns the PROGMEM header content.

    Args:
        midi_file_path: The path to the input MIDI file.

    Returns:
        A string containing the generated C++ header file content.

    Raises:
        ValueError: If the MIDI file is invalid.
    """
    try:
        midi_file = mido.MidiFile(midi_file_path)
    except Exception as e:
        raise ValueError(f"Error parsing MIDI file: {e}")

    notes: list[int] = []
    durations: list[int] = []

    active_notes: dict[int, dict[str, float]] = {}
    last_event_time: float = 0

    ticks_per_beat: int = midi_file.ticks_per_beat or 480
    tempo: int = 500000

    for msg in mido.merge_tracks(midi_file.tracks):
        if msg.is_meta and msg.type == "set_tempo":
            tempo = msg.tempo
            break

    def ticks_to_ms(ticks: int) -> float:
        """Converts MIDI ticks to milliseconds."""
        return (ticks / ticks_per_beat) * (tempo / 1000)

    merged_track = mido.merge_tracks(midi_file.tracks)

    for msg in merged_track:
        delta_time_ms = ticks_to_ms(msg.time)
        current_time_ms = last_event_time + delta_time_ms

        if msg.is_meta:
            continue

        if "channel" in msg.__dict__ and msg.channel == PERCUSSION_CHANNEL:
            continue

        if msg.type == "note_on" and msg.velocity > 0:
            if active_notes:
                highest_note = max(active_notes.keys())
                duration = current_time_ms - active_notes[highest_note]["start_time"]
                if duration > 0:
                    notes.append(highest_note)
                    durations.append(round(duration))
            elif delta_time_ms > 0 and not active_notes:
                notes.append(0)
                durations.append(round(delta_time_ms))

            active_notes[msg.note] = {"start_time": current_time_ms}

        elif msg.type == "note_off" or (msg.type == "note_on" and msg.velocity == 0):
            if msg.note in active_notes:
                if active_notes:
                    highest_note = max(active_notes.keys())
                    if msg.note == highest_note:
                        duration = (
                            current_time_ms - active_notes[msg.note]["start_time"]
                        )
                        if duration > 0:
                            notes.append(msg.note)
                            durations.append(round(duration))
                del active_notes[msg.note]

        last_event_time = current_time_ms

    notes_str = ", ".join(map(str, notes))
    durations_str = ", ".join(map(str, durations))

    header = f"""
#ifndef PITCHES_H
#define PITCHES_H

#include <avr/pgmspace.h>

const int notes[] PROGMEM = {{{notes_str}}};
const int durations[] PROGMEM = {{{durations_str}}};
const int melodySize = {len(notes)};

#endif
"""

    return header.strip()
