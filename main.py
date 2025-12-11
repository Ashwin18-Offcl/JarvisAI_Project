
import speech_recognition as sr
import pyttsx3

engine =pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def listen():
     r = sr.Recognizer()
     with sr.Microphone() as source:
        audio = r.listen(source)
        try:
           command = r.recognize_google(audio, language="en-IN")
           print("You said", command)
           return command
        except Exception:
           speak("Sorry, I did not catch that,")
           return""
        
speak("Hello Ashwin, how can I help you?")

while True:
    command = listen()
    if "stop" in command:
        speak("Goodbye.")
    elif "hello" in command:
        speak("Hello Ashwin, I am online.")
    else:
        speak("Processing you request.")
        
