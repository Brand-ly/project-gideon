import serial, time, json, queue, sys
import sounddevice as sd
import pyttsx3
from vosk import Model, KaldiRecognizer

# ====CONFIG===
port = "COM7"  # Update with your Arduino port
BAUD = 9600

# ====ARDUINO====
try:
    arduino = serial.Serial(port, BAUD, timeout=1)
    time.sleep(2)

except Exception as e:
    print(f"FATAL ERROR: Could not connect to Arduino. {e}")
    sys.exit(1) # Stop program if hardware fails

# ====VOICE====
engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)
engine.setProperty('rate', 155)

def speak(text):
    print("Gideon:", text)
    engine.say(text)
    engine.runAndWait()

# ====ASR====
q = queue.Queue()
def callback(indata, frames, time, status):
    q.put(bytes(indata))

model = Model("model")
rec = KaldiRecognizer(model, 16000)

# ==== MAIN ====
speak("Gideon online. Awaiting commands")

with sd.RawInputStream(
        samplerate=16000,
        blocksize=8000,
        dtype='int16',
        channels=1,
        device=1,  # <-- replace with your mic number
        callback=callback):
    while True:
        data = q.get()
        if rec.AcceptWaveform(data):
            result = json.loads(rec.Result())
            text = result.get("text", "")
            if text:
                print("You:", text)

                if "flame on" in text:
                    speak("Turning the lights on.")
                    arduino.write(b'1')

                elif "flame off" in text:
                    speak("Turning the lights off")
                    arduino.write(b'0')

                elif "die" in text:
                    speak("Shutting down. Goodbye")
                    break