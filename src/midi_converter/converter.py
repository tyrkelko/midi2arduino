"""
Core MIDI conversion logic.
"""

import mido
from .constants import PERCUSSION_CHANNEL


def midi_to_hz(note: int) -> int:
    """
    Converts a MIDI note number to its corresponding frequency in Hertz.
    A note of 0 is treated as a rest and remains 0.
    """
    if note == 0:
        return 0  # Rest
    # A4 = MIDI note 69 = 440 Hz
    frequency = 440.0 * (2.0 ** ((note - 69.0) / 12.0))
    return int(round(frequency))


def convert_midi_to_progmem(midi_file_path: str) -> str:
    """
    Loads a MIDI file, processes it with a robust time-based algorithm,
    and returns the PROGMEM header content with frequencies in Hz.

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

    # --- Step 1: Get all note events with absolute start/end times in ms ---
    events = []
    current_time_ms = 0.0
    tempo = 500000  # Default tempo (120 bpm)
    ticks_per_beat = midi_file.ticks_per_beat or 480

    active_notes = {}

    for msg in mido.merge_tracks(midi_file.tracks):
        delta_ticks = msg.time
        current_time_ms += mido.tick2second(delta_ticks, ticks_per_beat, tempo) * 1000

        if msg.is_meta and msg.type == "set_tempo":
            tempo = msg.tempo
        elif 'channel' in msg.__dict__ and msg.channel == PERCUSSION_CHANNEL:
            continue
        elif msg.type == "note_on" and msg.velocity > 0:
            active_notes[msg.note] = current_time_ms
        elif msg.type == "note_off" or (msg.type == "note_on" and msg.velocity == 0):
            if msg.note in active_notes:
                start_time = active_notes.pop(msg.note)
                end_time = current_time_ms
                if end_time > start_time:
                    events.append({
                        "pitch": msg.note,
                        "start": start_time,
                        "end": end_time
                    })

    # --- Step 2: Use a scan-line algorithm to determine the melody ---
    if not events:
        final_notes = []
        final_durations = []
    else:
        time_points = set()
        for event in events:
            time_points.add(event["start"])
            time_points.add(event["end"])
        
        sorted_times = sorted(list(time_points))

        final_notes = []
        final_durations = []
        
        for i in range(len(sorted_times) - 1):
            current_time = sorted_times[i]
            next_time = sorted_times[i+1]
            duration = next_time - current_time

            if duration < 1:
                continue

            mid_point_time = current_time + duration / 2
            highest_pitch = 0
            for event in events:
                if event["start"] <= mid_point_time < event["end"]:
                    if event["pitch"] > highest_pitch:
                        highest_pitch = event["pitch"]
            
            if final_notes and final_notes[-1] == highest_pitch:
                final_durations[-1] += round(duration)
            else:
                final_notes.append(highest_pitch)
                final_durations.append(round(duration))
    
    # --- Step 3: Convert MIDI notes to frequencies and generate header ---
    final_frequencies = [midi_to_hz(note) for note in final_notes]
    
    notes_str = ", ".join(map(str, final_frequencies))
    durations_str = ", ".join(map(str, final_durations))

    header = f"""
#ifndef PITCHES_H
#define PITCHES_H

#if defined(ARDUINO_ARCH_AVR)
  #include <avr/pgmspace.h>
#else
  #include <pgmspace.h>
#endif

const int notes[] PROGMEM = {{{notes_str}}};
const int durations[] PROGMEM = {{{durations_str}}};
const int melodySize = {len(final_frequencies)};

#endif
"""
    return header.strip()
