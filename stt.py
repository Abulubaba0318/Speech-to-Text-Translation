import sounddevice as sd
import vosk
import queue
import sys
import json
from colorama import Fore, Style, init
import pyautogui
from collections import deque
import time
import os
from scipy.signal import butter, lfilter
import numpy as np

init(autoreset=True)

MODEL_PATH = "vosk-model-small-en-us-0.15" 
SAMPLE_RATE = 16000
CHUNK_DURATION = 1.0
WRITE_TO_KEYBOARD = False   
WRITE_INTERVAL = 0.005     
MAX_SENTENCES = 5         

model = vosk.Model(MODEL_PATH)
rec = vosk.KaldiRecognizer(model, SAMPLE_RATE)
q = queue.Queue()
full_sentences = deque(maxlen = MAX_SENTENCES)

def butter_bandpass(lowcut, highcut, fs, order=5):
    nyq = 0.8 * fs
    low = lowcut / nyq
    high = highcut / nyq
    b, a = butter(order, [low, high], btype='band')
    return b, a

def bandpass_filter(data, lowcut = 300, highcut = 3400, fs = SAMPLE_RATE):
    b, a = butter_bandpass(lowcut, highcut, fs)
    return lfilter(b, a, data)

def audio_callback(indata, frames, time_info, status):
    if status:
        print(status, file=sys.stderr)
    filtered = bandpass_filter(np.frombuffer(indata, dtype=np.int16))
    q.put(filtered.astype(np.int16).tobytes())

def clear_console():
    os.system('cls' if os.name == 'nt' else 'clear')

def display_text(new_sentence=""):
    clear_console()
    text_output = ""
    for i, sentence in enumerate(full_sentences):
        color = Fore.YELLOW if i % 2 == 0 else Fore.CYAN
        text_output += color + sentence + Style.RESET_ALL + " "
    if new_sentence:
        text_output += Fore.YELLOW + new_sentence + Style.RESET_ALL
    print(text_output, flush = True)

print(Fore.CYAN + "CPU-only Vosk STT running...")
print(Fore.CYAN + "Press Ctrl+C to stop.\n")

try:
    with sd.RawInputStream(samplerate = SAMPLE_RATE, blocksize = 8000, dtype = 'int16',
                           channels = 1, callback = audio_callback):
        while True:
            data = q.get()
            if rec.AcceptWaveform(data):
                result = json.loads(rec.Result())
                text = result.get("text", "").strip()
                if text:
                    text = text.replace(" um ", " ").replace(" uh ", " ")
                    full_sentences.append(text)
                    display_text()
                    if WRITE_TO_KEYBOARD:
                        pyautogui.write(text + " ", interval=WRITE_INTERVAL)

except KeyboardInterrupt:
    print(Fore.RED + "\nTranscription stopped by user. Exiting...")
    exit(0)
