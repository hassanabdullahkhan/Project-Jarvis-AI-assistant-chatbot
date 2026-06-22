import speech_recognition as sr
import pyttsx3
import pywhatkit
import wikipedia
import datetime
import os

# Voice Engine
engine = pyttsx3.init()

def talk(text):
    print("Jarvis:", text)
    engine.say(text)
    engine.runAndWait()

# Listen Function
def take_command():
    command = ""

    try:
        listener = sr.Recognizer()

        with sr.Microphone() as source:
            print("Listening...")
            listener.adjust_for_ambient_noise(source)
            voice = listener.listen(source)

            command = listener.recognize_google(voice)
            command = command.lower()

            print("You said:", command)

    except:
        pass

    return command

# Main Program
talk("Hello MBA, I am your AI assistant")

while True:

    command = take_command()

    # Open YouTube
    if "youtube" in command:
        talk("Opening YouTube")
        pywhatkit.playonyt("YouTube")

    # Open Google
    elif "google" in command:
        talk("Opening Google")
        os.system("start chrome")

    # Time
    elif "time" in command:
        time = datetime.datetime.now().strftime('%I:%M %p')
        talk("Current time is " + time)

    # Wikipedia Search
    elif "who is" in command:
        person = command.replace("who is", "")
        info = wikipedia.summary(person, 1)
        talk(info)

    # Open Notepad
    elif "notepad" in command:
        talk("Opening Notepad")
        os.system("notepad")

    # Exit
    elif "exit" in command or "stop" in command:
        talk("Goodbye")
        break

    elif command != "":
        talk("Sorry, I did not understand")