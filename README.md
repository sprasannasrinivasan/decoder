# Morse Audio Decoder (CTF Tool)

A lightweight Python utility designed to extract and decode Morse code signals from audio files (`.mp3`, `.wav`, etc.). This tool uses digital signal processing to identify audio "envelopes," allowing it to differentiate between dots, dashes, and gaps even in files with varying speeds or background noise.

## 🛠 Features

* **Automated Timing Calibration:** Uses the 25th percentile of beep durations to automatically calculate the "unit length" (dot duration) for the specific file.
* **Punctuation Support:** Includes standard Morse characters and common CTF symbols like colons and parentheses.
* **Gap Detection:** Properly identifies letter gaps (1 unit) and word gaps (7 units) to produce readable text.
* **Dynamic Processing:** Converts audio to mono and extracts the signal envelope via a moving average to reduce noise interference.

## 📋 Prerequisites

Before running the script, ensure you have the necessary Python libraries and system binaries installed.

### 1. Install System Dependencies

`pydub` requires **ffmpeg** to process compressed audio like MP3s.

```bash
sudo apt update && sudo apt install ffmpeg -y

```

### 2. Install Python Libraries

```bash
pip install numpy pydub

```

## 🚀 Usage

Run the script by passing the audio file as a command-line argument:

```bash
python3 morse_decoder.py <audio_file>

```

## 🔍 How it Works

1. **Normalization:** The script calculates the moving average of the audio volume to create a smooth "envelope."
2. **Thresholding:** It sets a trigger point (30% of max volume) to decide when the audio is "ON" (beep) or "OFF" (silence).
3. **State Measurement:** It measures the duration of every "ON" and "OFF" state in seconds.
4. **Translation:**
* **Beeps:** Short beeps become dots `.`, long beeps become dashes `-`.
* **Silences:** Medium silences act as letter separators; long silences act as word separators.

