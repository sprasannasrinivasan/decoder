# Morse Code WAV Decoder

A lightweight Python utility that uses Digital Signal Processing (DSP) to extract and decode Morse code from audio files (`.wav`). It utilizes bandpass filtering and amplitude envelope detection to handle noisy recordings and varying speeds.

## 🚀 Features

* **Noise Reduction:** Includes a Butterworth bandpass filter (400Hz - 1000Hz) to isolate Morse tones.
* **Adaptive Timing:** Automatically calculates the "Unit" length (WPM) using the median duration of detected pulses.
* **Robust Detection:** Uses amplitude smoothing to prevent "flutter" during decoding.

## 🛠 Installation

1. **Clone or download** this repository.
2. **Install dependencies:** This script requires `numpy` for data manipulation and `scipy` for audio handling and signal filtering.
```bash
pip install numpy scipy

```

## 💻 Usage

Run the script from your terminal by passing the path to your `.wav` file as an argument:

```bash
python morse_decoder.py test.wav

```

### Input Requirements

* **Format:** Standard PCM `.wav` file.
* **Channels:** Supports both Mono and Stereo (Stereo is automatically downmixed to Mono).
* **Audio Quality:** Works best with clear, consistent tones.
