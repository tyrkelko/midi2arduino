# Data Model: Python MIDI to PROGMEM Converter

## Entities

### Note Event
Represents a musical note or a period of silence (rest).

- **pitch**: `int` (0-127 for notes, 0 for rests)
- **duration**: `int` (in milliseconds)

### Track Melody
A chronological sequence of `Note Event` objects. This is an intermediate representation used during processing.

- **events**: `list[NoteEvent]`

### Merged Melody
The final monophonic sequence of `Note Event` objects after merging all tracks.

- **events**: `list[NoteEvent]`
