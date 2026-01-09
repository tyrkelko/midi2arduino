"""
Core MIDI conversion logic.
"""

import mido
from .constants import PERCUSSION_CHANNEL


def convert_midi_to_progmem(midi_file_path: str) -> str:
    """
    Loads a MIDI file, processes it with a robust time-based algorithm,
    and returns the PROGMEM header content.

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

    # Use a dictionary to track the start time of active notes
    active_notes = {}

    for msg in mido.merge_tracks(midi_file.tracks):
        # Update current time
        delta_ticks = msg.time
        current_time_ms += mido.tick2second(delta_ticks, ticks_per_beat, tempo) * 1000

        if msg.is_meta and msg.type == "set_tempo":
            tempo = msg.tempo
        elif 'channel' in msg.__dict__ and msg.channel == PERCUSSION_CHANNEL:
            continue
        elif msg.type == "note_on" and msg.velocity > 0:
            # Store the note and its start time
            active_notes[msg.note] = current_time_ms
        elif msg.type == "note_off" or (msg.type == "note_on" and msg.velocity == 0):
            if msg.note in active_notes:
                # Note has ended, create an event
                start_time = active_notes.pop(msg.note)
                end_time = current_time_ms
                if end_time > start_time:  # Only add notes with positive duration
                    events.append({
                        "pitch": msg.note,
                        "start": start_time,
                        "end": end_time
                    })

    # --- Step 2: Use a scan-line algorithm to determine the melody ---
    if not events:
        # Handle empty or silent MIDI files
        final_notes = []
        final_durations = []
    else:
        # Get all unique time points (starts and ends of notes)
        time_points = set()
        for event in events:
            time_points.add(event["start"])
            time_points.add(event["end"])
        
        sorted_times = sorted(list(time_points))

        final_notes = []
        final_durations = []
        last_time = sorted_times[0]

        for i in range(len(sorted_times) - 1):
            current_time = sorted_times[i]
            next_time = sorted_times[i+1]
            duration = next_time - current_time

            if duration < 1:  # Ignore tiny slivers of time
                continue

            # Find the highest note active during this time slice
            mid_point_time = current_time + duration / 2
            highest_pitch = 0
            for event in events:
                if event["start"] <= mid_point_time < event["end"]:
                    if event["pitch"] > highest_pitch:
                        highest_pitch = event["pitch"]
            
            # Append the note/rest and its duration
            if final_notes and final_notes[-1] == highest_pitch:
                # If the pitch is the same as the last one, just extend the duration
                final_durations[-1] += round(duration)
            else:
                final_notes.append(highest_pitch)
                final_durations.append(round(duration))
    
    # --- Step 3: Generate the C++ header file ---
    notes_str = ", ".join(map(str, final_notes))
    durations_str = ", ".join(map(str, final_durations))

    header = f"""
#ifndef PITCHES_H
#define PITCHES_H

#include <pgmspace.h>

const int notes[] PROGMEM = {{{notes_str}}};
const int durations[] PROGMEM = {{{durations_str}}};
const int melodySize = {len(final_notes)};

#endif
"""
    return header.strip()