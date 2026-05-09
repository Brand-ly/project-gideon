import sounddevice as sd  
import queue, json, sys
from vosk import Model, KaldiRecognizer

q = queue.Queue()

def callback(indata, frames, time, status):
    q.put(bytes(indata))


model = Model("model")
rec = KaldiRecognizer(model, 16000)

print("GIDEON LISTENING (Ctrl+c to stop)")

with sd.RawInputStream(
        samplerate=16000,
        blocksize=8000,
        dtype='int16',
        channels=1,
        device=1,  # <-- replace with your mic number
        callback=callback):
    while True:
        data=q.get()
        if rec.AcceptWaveform(data):
            result = json.loads(rec.Result())
            text = result.get("text", "")
            if text:
                print("You said:", text)