import subprocess
import os

def test_successful_conversion():
    # Create a dummy midi file
    with open("test.mid", "wb") as f: # Write in binary mode
        # A minimal valid MIDI file (header, track header, end of track)
        f.write(b'MThd\x00\x00\x00\x06\x00\x01\x00\x01\x01\xe0MTrk\x00\x00\x00\x04\x00\xff/\x00')

    result = subprocess.run(["python", "-m", "src.midi_converter", "test.mid"], capture_output=True, text=True)
    assert result.returncode == 0
    assert "Successfully converted test.mid to pitches.h" in result.stdout
    assert os.path.exists("pitches.h")
    os.remove("test.mid")
    os.remove("pitches.h")

def test_non_existent_file():
    result = subprocess.run(["python", "-m", "src.midi_converter", "nonexistent.mid"], capture_output=True, text=True)
    assert result.returncode == 1
    assert "Error: File not found: nonexistent.mid" in result.stdout
    
def test_invalid_file():
    with open("invalid.mid", "w") as f:
        f.write("this is not a midi file")
    result = subprocess.run(["python", "-m", "src.midi_converter", "invalid.mid"], capture_output=True, text=True)
    assert result.returncode == 1
    assert "Error: Error parsing MIDI file" in result.stdout
    os.remove("invalid.mid")