import speech_recognition as sr
import pyttsx3

def speak(text):
    engine = pyttsx3.init()
    engine.setProperty("rate", 170)
    engine.setProperty("volume", 1.0)
    engine.say(text)
    engine.runAndWait()
    engine.stop()

def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        audio = r.listen(source)
    try:
        return r.recognize_google(audio, language="en-in").lower()
    except:
        return ""

# -------- MAIN --------
while True:
    command = listen()

    if command == "":
        continue

    print("Heard:", command)

    if "hey kini" in command:
        speak("Yes")

    elif "hello kini" in command or "hello" in command:
        speak("Hello")

    elif "your name" in command:
        speak("My name is Kini")

    elif "stop" in command or "exit" in command:
        speak("Shutting down")
        break
