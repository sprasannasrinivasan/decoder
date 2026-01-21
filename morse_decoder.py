import sys
import numpy as np
from pydub import AudioSegment

# Comprehensive Morse Dictionary
MORSE_CODE_DICT = {
    '.-':'A', '-...':'B', '-.-.':'C', '-..':'D', '.':'E', '..-.':'F', '--.':'G', '....':'H',
    '..':'I', '.---':'J', '-.-':'K', '.-..':'L', '--':'M', '-.':'N', '---':'O', '.--.':'P',
    '--.-':'Q', '.-.':'R', '...':'S', '-':'T', '..-':'U', '...-':'V', '.--':'W', '-..-':'X',
    '-.--':'Y', '--..':'Z', '-----':'0', '.----':'1', '..---':'2', '...--':'3', '....-':'4',
    '.....':'5', '-....':'6', '--...':'7', '---..':'8', '----.':'9', '---...':':', '..--..':'?',
    '.-.-.-':'.', '--..--':',', '-....-':'-', '-.--.':'(', '-.--.-':')', '.--.-.':'@', '...-..-':'$'
}

def translate_morse(morse_string):
    # Split by triple space for words, single space for characters
    words = morse_string.strip().split('   ')
    decoded = []
    for word in words:
        letters = word.split(' ')
        decoded_word = "".join([MORSE_CODE_DICT.get(l, '[?]') for l in letters])
        decoded.append(decoded_word)
    return " ".join(decoded)

def process_audio(filename):
    print(f"[*] Analyzing: {filename}")
    # 1. Load file
    audio = AudioSegment.from_file(filename).set_channels(1)
    samples = np.array(audio.get_array_of_samples())
    sample_rate = audio.frame_rate

    # 2. Envelope and Smoothing
    envelope = np.abs(samples)
    window = int(sample_rate / 100)
    smoothed = np.convolve(envelope, np.ones(window)/window, mode='same')

    # 3. Dynamic Thresholding (Auto-adjusts for quiet files)
    threshold = np.percentile(smoothed, 90) * 0.4
    is_on = smoothed > threshold

    # 4. Measure State Durations
    diff = np.diff(is_on.astype(int))
    changes = np.where(diff != 0)[0]
    durations = np.diff(changes) / sample_rate
    states = is_on[changes[:-1] + 1]

    # 5. Timing Calibration
    beeps = durations[states == True]
    if len(beeps) == 0: return ""
    
    # Dot length is typically the most frequent short duration
    dot_len = np.median(beeps) if len(beeps) < 10 else np.percentile(beeps, 20)
    
    morse_str = ""
    for i, d in enumerate(durations):
        if states[i]: # Sound
            morse_str += "-" if d > dot_len * 2 else "."
        else: # Silence
            if d > dot_len * 6: morse_str += "   " # Word gap
            elif d > dot_len * 2: morse_str += " "  # Letter gap
            
    return morse_str

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 decode_pro.py <file>")
        sys.exit(1)

    raw = process_audio(sys.argv[1])
    print(f"\n[+] Raw Morse: {raw}")
    print(f"[+] Decoded:   {translate_morse(raw)}\n")