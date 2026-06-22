import customtkinter as ctk
import threading
import math
import datetime
import os
import webbrowser

import speech_recognition as sr
import pyttsx3
import pywhatkit
import wikipedia


# =========================
# Voice Engine Setup
# =========================

engine = pyttsx3.init()
engine.setProperty("rate", 170)


def speak(text):
    update_status("Jarvis: " + text)
    engine.say(text)
    engine.runAndWait()


# =========================
# GUI Helper
# =========================

def update_status(text):
    app.after(0, lambda: status_label.configure(text=text))


def update_command(text):
    app.after(0, lambda: command_label.configure(text=text))


# =========================
# Voice Recognition
# =========================

def take_command():
    recognizer = sr.Recognizer()

    try:
        with sr.Microphone() as source:
            update_status("Listening...")
            update_command("Speak now...")

            recognizer.adjust_for_ambient_noise(source, duration=1)

            audio = recognizer.listen(
                source,
                timeout=8,
                phrase_time_limit=6
            )

            update_status("Recognizing...")

            command = recognizer.recognize_google(audio)
            command = command.lower()

            print("You said:", command)
            update_command("You said: " + command)

            return command

    except sr.WaitTimeoutError:
        print("Error: Listening timeout")
        update_status("No voice detected")
        update_command("Please speak after pressing the button")
        return ""

    except sr.UnknownValueError:
        print("Error: Could not understand audio")
        update_status("Could not understand")
        update_command("Try speaking clearly")
        return ""

    except sr.RequestError:
        print("Error: Internet/Google recognition issue")
        update_status("Internet issue")
        update_command("Google speech service not responding")
        return ""

    except Exception as e:
        print("Error:", e)
        update_status("Mic error")
        update_command(str(e))
        return ""


# =========================
# Assistant Logic
# =========================

def process_command(command):
    if command == "":
        return

    if "youtube" in command:
        speak("Opening YouTube")
        webbrowser.open("https://www.youtube.com")

    elif "google" in command:
        speak("Opening Google")
        webbrowser.open("https://www.google.com")

    elif "search" in command:
        query = command.replace("search", "").strip()

        if query:
            speak("Searching " + query)
            webbrowser.open("https://www.google.com/search?q=" + query)
        else:
            speak("What should I search?")

    elif "play" in command:
        song = command.replace("play", "").strip()

        if song:
            speak("Playing " + song)
            pywhatkit.playonyt(song)
        else:
            speak("What should I play?")

    elif "time" in command:
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        speak("Current time is " + current_time)

    elif "date" in command:
        current_date = datetime.datetime.now().strftime("%d %B %Y")
        speak("Today is " + current_date)

    elif "notepad" in command:
        speak("Opening Notepad")
        os.system("notepad")

    elif "calculator" in command:
        speak("Opening Calculator")
        os.system("calc")

    elif "who is" in command:
        try:
            person = command.replace("who is", "").strip()

            if person:
                speak("Searching Wikipedia")
                info = wikipedia.summary(person, sentences=1)
                speak(info)
            else:
                speak("Please tell me the name")

        except Exception as e:
            print("Wikipedia Error:", e)
            speak("Sorry, I could not find information")

    elif "what is" in command:
        try:
            topic = command.replace("what is", "").strip()

            if topic:
                speak("Searching Wikipedia")
                info = wikipedia.summary(topic, sentences=1)
                speak(info)
            else:
                speak("Please tell me the topic")

        except Exception as e:
            print("Wikipedia Error:", e)
            speak("Sorry, I could not find information")

    elif "stop" in command or "exit" in command or "close" in command:
        speak("Goodbye")
        app.after(500, app.destroy)

    else:
        speak("Sorry, I did not understand this command")


def start_assistant():
    listen_button.configure(state="disabled", text="Listening...")
    update_status("Starting...")
    update_command("")

    command = take_command()
    process_command(command)

    app.after(0, lambda: listen_button.configure(
        state="normal",
        text="Start Listening"
    ))

    if command != "":
        update_status("Ready...")


def start_thread():
    thread = threading.Thread(target=start_assistant)
    thread.daemon = True
    thread.start()


# =========================
# GUI Design
# =========================

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.geometry("800x550")
app.title("MBA AI Assistant - Mini Jarvis")
app.resizable(False, False)

main_frame = ctk.CTkFrame(app, corner_radius=25)
main_frame.pack(padx=25, pady=25, fill="both", expand=True)

title_label = ctk.CTkLabel(
    main_frame,
    text="JARVIS AI ASSISTANT",
    font=("Arial", 34, "bold")
)
title_label.pack(pady=(30, 5))

subtitle_label = ctk.CTkLabel(
    main_frame,
    text="Voice Controlled Intelligent Assistant",
    font=("Arial", 16)
)
subtitle_label.pack(pady=(0, 25))

orb_label = ctk.CTkLabel(
    main_frame,
    text="●",
    font=("Arial", 120)
)
orb_label.pack(pady=5)

status_label = ctk.CTkLabel(
    main_frame,
    text="Ready...",
    font=("Arial", 20, "bold")
)
status_label.pack(pady=(20, 5))

command_label = ctk.CTkLabel(
    main_frame,
    text="Press Start Listening and speak a command",
    font=("Arial", 15),
    wraplength=650
)
command_label.pack(pady=(5, 25))

listen_button = ctk.CTkButton(
    main_frame,
    text="Start Listening",
    font=("Arial", 18, "bold"),
    width=220,
    height=50,
    corner_radius=20,
    command=start_thread
)
listen_button.pack(pady=10)

hint_label = ctk.CTkLabel(
    main_frame,
    text='Try: "open youtube", "what is the time", "open notepad", "who is Elon Musk"',
    font=("Arial", 13),
    wraplength=700
)
hint_label.pack(pady=(20, 0))


# =========================
# Animation
# =========================

pulse = 0

def animate_orb():
    global pulse

    pulse += 0.12
    size = int(110 + 18 * math.sin(pulse))

    orb_label.configure(font=("Arial", size))

    app.after(35, animate_orb)


animate_orb()

speak("Hello MBA, I am ready")

app.mainloop()