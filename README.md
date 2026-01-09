# midi2arduino: MIDI to Arduino PROGMEM Converter & Player

## Project Overview

`midi2arduino` is a two-part project designed to convert standard MIDI files into an Arduino-compatible C++ header file, which can then be played on an Arduino or ESP32 board. The project consists of:

1.  **Python MIDI Converter**: A command-line tool that processes MIDI files, merges tracks by highest pitch priority (ignoring percussion channels), converts MIDI note numbers to frequencies (Hz), and generates a `pitches.h` header file.
2.  **Arduino Player**: A static Arduino sketch (`main.cpp`) that reads the generated `pitches.h` file from PROGMEM (program memory) and plays the melody using the `tone()` function.

This allows you to take any MIDI melody and easily embed it into your Arduino projects without complex real-time MIDI parsing on the microcontroller.

## Features

*   Converts multi-track MIDI files into a single monophonic melody.
*   Prioritizes the highest pitch when notes overlap.
*   Ignores MIDI percussion channel (Channel 10).
*   Generates C++ header with note frequencies (Hz) and durations, optimized for `PROGMEM` to save SRAM.
*   Cross-platform Arduino code compatible with AVR (e.g., Uno) and ESP32 (e.g., ESP32-C3) boards.

## Supported Boards

This project officially supports:

*   **Arduino Uno/Nano** (AVR architecture)
*   **ESP32-C3 DevKitM-1** (RISC-V architecture)

Other compatible AVR and ESP32 boards should also work, but may require minor adjustments to `platformio.ini`.

## Hardware Setup: Wiring a Speaker

To hear the melody, you'll need to connect a small speaker or piezo buzzer to your Arduino/ESP32 board.

1.  Connect one terminal of the speaker/buzzer to **Digital Pin 8** on your Arduino/ESP32 board.
2.  Connect the other terminal of the speaker/buzzer to **GND** (Ground) on your board.

```arduino
// Speaker connected to Digital Pin 8
const int SPEAKER_PIN = 8;
```

## Python MIDI Converter Usage

### Prerequisites

*   Python 3.12+ (or compatible version)
*   `mido` library: Install using pip within a virtual environment:
    ```bash
    python3 -m venv .venv
    source .venv/bin/activate
    pip install mido
    ```

### How to use the script

1.  **Activate your Python virtual environment** (if you created one):
    ```bash
    source .venv/bin/activate
    ```
2.  **Place your MIDI file** (e.g., `my_melody.mid`) in your desired working directory.
3.  **Run the converter** from the command line, providing the path to your MIDI file:
    ```bash
    python -m src.midi_converter my_melody.mid
    ```

    *Example Output:*
    ```
    Successfully converted my_melody.mid to include/avr/pitches.h
    ```

4.  The script will generate a file named `pitches.h` in the `include/avr/` directory within your project structure. This file contains the `notes` (frequencies in Hz) and `durations` (in milliseconds) arrays.

## Arduino Player Usage with PlatformIO

This project is set up to be built and uploaded using PlatformIO.

### Prerequisites

*   [PlatformIO Core](https://platformio.org/install/cli) or [PlatformIO IDE](https://platformio.org/install/ide)

### Project Structure

```
midi2arduino/
├── platformio.ini         // PlatformIO configuration for your board(s)
├── include/
│   └── avr/
│       └── pitches.h      // Generated header from the Python script
└── src/
    └── main.cpp           // Arduino player sketch
```

### Compiling and Uploading

1.  **Ensure `pitches.h` is generated** by running the Python script as described above.
2.  **Open your terminal** in the `midi2arduino` root directory (where `platformio.ini` is located).
3.  **To build and upload for the ESP32-C3 DevKitM-1** (default environment):
    ```bash
    pio run -t upload
    ```
    or, specifically targeting the environment:
    ```bash
    pio run -e esp32-c3-devkitm-1 -t upload
    ```
4.  **To build and upload for an Arduino Uno**:
    ```bash
    pio run -e uno -t upload
    ```

PlatformIO will handle compiling `main.cpp` (which includes `pitches.h`) and uploading it to your connected board. Once uploaded, your board should start playing the converted MIDI melody through the connected speaker.
