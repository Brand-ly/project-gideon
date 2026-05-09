import pyttsx3

engine = pyttsx3.init()

voices = engine.getProperty('voices')
# Windows usually:
# voices[1] = female
engine.setProperty('voice', voices[1].id)
engine.setProperty('rate', 155)

engine.say("Gideon interface online. All systems normal.")
engine.runAndWait()