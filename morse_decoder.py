import sys
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, lfilter

MORSE_CODE_DICT = {
    '.-': 'A', '-...': 'B', '-.-.': 'C', '-..': 'D', '.': 'E', 
    '..-.': 'F', '--.': 'G', '....': 'H', '..': 'I', '.---': 'J', 
    '-.-': 'K', '.-..': 'L', '--': 'M', '-.': 'N', '---': 'O', 
    '.--.': 'P', '--.-': 'Q', '.-.': 'R', '...': 'S', '-': 'T', 
    '..-': 'U', '...-': 'V', '.--': 'W', '-..-': 'X', '-.--': 'Y', 
    '--..': 'Z', '.----': '1', '..---': '2', '...--': '3', '....-': '4', 
    '.....': '5', '-....': '6', '--...': '7', '---..': '8', '----.': '9', 
    '-----': '0'
}

def bandpass_filter(data, lowcut, highcut, fs, order=5):
    nyq = 0.5 * fs
    low = lowcut / nyq
    high = highcut / nyq
    b, a = butter(order, [low, high], btype='band')
    return lfilter(b, a, data)

def decode_wav(file_path):
    try:
        sample_rate, data = wavfile.read(file_path)
    except Exception as e:
        return f"Error reading file: {e}"

    if len(data.shape) > 1: data = data[:, 0]
    
    # Filter to isolate common Morse frequencies (around 700Hz)
    filtered_data = bandpass_filter(data, 400, 1000, sample_rate)
    
    # Create amplitude envelope
    envelope = np.abs(filtered_data)
    window_size = int(sample_rate * 0.02)
    smoothed = np.convolve(envelope, np.ones(window_size)/window_size, mode='same')
    
    # Thresholding
    binary_signal = (smoothed > (np.max(smoothed) * 0.3)).astype(int)
    
    # Timing extraction
    diff = np.diff(binary_signal)
    starts = np.where(diff == 1)[0]
    ends = np.where(diff == -1)[0]
    
    if len(starts) == 0: return "No signal detected."
    if ends[0] < starts[0]: ends = ends[1:]
    if starts[-1] > ends[-1]: starts = starts[:-1]
    
    durations = (ends - starts) / sample_rate
    gaps = (starts[1:] - ends[:-1]) / sample_rate
    
    # Use the median of short pulses as the 'unit' (dot length)
    unit = np.median(durations)
    
    # Parse Morse symbols
    encoded_message = ""
    for i in range(len(durations)):
        encoded_message += "-" if durations[i] > unit * 2.5 else "."
        if i < len(gaps):
            if gaps[i] > unit * 5: encoded_message += " / "
            elif gaps[i] > unit * 2: encoded_message += " "
            
    # Convert to text
    words = encoded_message.split(" / ")
    decoded = []
    for word in words:
        chars = word.split(" ")
        decoded.append("".join([MORSE_CODE_DICT.get(c, "?") for c in chars]))
    
    return " ".join(decoded)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python decode.py <filename.wav>")
    else:
        print(decode_wav(sys.argv[1]))
