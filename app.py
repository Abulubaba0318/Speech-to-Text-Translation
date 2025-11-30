import sounddevice as sd
import vosk
import queue
import json
import gradio as gr

MODEL_PATH = "vosk-model-small-en-us-0.15"
SAMPLE_RATE = 16000
BLOCK_SIZE = 3000

model = vosk.Model(MODEL_PATH)
recognizer = vosk.KaldiRecognizer(model, SAMPLE_RATE)

audio_q = queue.Queue()

def callback(indata, frames, time, status):
    audio_q.put(bytes(indata))

def speech_stream():
    with sd.RawInputStream(samplerate = SAMPLE_RATE, blocksize = BLOCK_SIZE, dtype = 'int16',
                           channels=1, callback=callback):

        full_text = ""

        while True:
            data = audio_q.get()
            if recognizer.AcceptWaveform(data):
                result = json.loads(recognizer.Result())
                if "text" in result:
                    full_text += result["text"] + " "
                    yield gr.update(value=full_text)

            else:
                partial = json.loads(recognizer.PartialResult())
                if "partial" in partial:
                    yield gr.update(value=full_text + " " + partial["partial"])

with gr.Blocks() as demo:
    gr.Markdown("Real-Time Speech-to-Text (Vosk + Gradio)")
    
    output_box = gr.Textbox(label = "Live Transcription", lines = 10)
    
    start_btn = gr.Button("Start Transcription")

    start_btn.click(speech_stream, outputs = output_box)

demo.launch()
