import customtkinter as ctk
import threading
import math
import datetime
import os
import webbrowser
import requests
import time
import queue

import speech_recognition as sr
import pyttsx3
import pywhatkit


# =========================
# SETTINGS
# =========================

OLLAMA_MODEL = "llama3.2:3b"
OLLAMA_URL = "http://localhost:11434/api/chat"

wake_mode = False
voice_queue = queue.Queue()


# =========================
# GUI UPDATE HELPERS
# =========================

def update_status(text):
    app.after(0, lambda: status_label.configure(text=text))


def update_command(text):
    app.after(0, lambda: command_label.configure(text=text))


def add_to_chat(text):
    def task():
        chat_box.configure(state="normal")
        chat_box.insert("end", text + "\n\n")
        chat_box.see("end")
        chat_box.configure(state="disabled")

    app.after(0, task)


def clear_chat():
    def task():
        chat_box.configure(state="normal")
        chat_box.delete("1.0", "end")
        chat_box.insert(
            "end",
            "Jarvis ready.\n\n"
            "Wake mode auto-start hai.\n"
            "Bas bolo: hey jarvis\n\n"
            "Phir command bolo:\n"
            "what is the time\n"
            "open youtube\n"
            "open notepad\n"
            "play pasoori\n"
            "who is Elon Musk\n"
            "explain artificial intelligence\n\n"
        )
        chat_box.configure(state="disabled")

    app.after(0, task)


# =========================
# VOICE ENGINE QUEUE
# =========================

def voice_worker():
    try:
        engine = pyttsx3.init()
        engine.setProperty("rate", 145)
    except Exception as e:
        print("Voice engine init error:", e)
        return

    while True:
        item = voice_queue.get()

        if item is None:
            break

        text, done_event = item

        try:
            print("Jarvis Voice:", text)
            update_status("Speaking...")
            engine.say(text)
            engine.runAndWait()
            update_status("Ready...")
        except Exception as e:
            print("Voice Engine Error:", e)
            update_status("Voice error")
        finally:
            if done_event:
                done_event.set()

        voice_queue.task_done()


def speak(text):
    done = threading.Event()
    voice_queue.put((text, done))
    done.wait()


# =========================
# SPEECH RECOGNITION
# =========================

def recognize_audio(timeout=8, phrase_time_limit=6):
    recognizer = sr.Recognizer()

    try:
        with sr.Microphone() as source:
            recognizer.adjust_for_ambient_noise(source, duration=1)

            audio = recognizer.listen(
                source,
                timeout=timeout,
                phrase_time_limit=phrase_time_limit
            )

            command = recognizer.recognize_google(audio, language="en-US")
            command = command.lower().strip()

            print("Heard:", command)
            return command

    except sr.WaitTimeoutError:
        return ""

    except sr.UnknownValueError:
        return ""

    except sr.RequestError as e:
        print("Speech Recognition Request Error:", e)
        return ""

    except Exception as e:
        print("Mic Error:", e)
        return ""


def listen_for_command():
    update_status("Listening for command...")
    update_command("Say your command now...")

    command = recognize_audio(timeout=12, phrase_time_limit=10)

    if command:
        update_command("You said: " + command)
    else:
        update_command("Command samajh nahi aayi")

    return command


# =========================
# OLLAMA LOCAL AI
# =========================

def ask_ollama(question):
    try:
        print("Sending to Ollama:", question)
        update_status("Thinking with Ollama...")
        add_to_chat("🧠 Jarvis is thinking locally...")

        payload = {
            "model": OLLAMA_MODEL,
            "stream": False,
            "messages": [
                {
                    "role": "system",
                    "content": (
                        "You are Jarvis, a helpful local AI assistant. "
                        "Reply in simple English or Roman Urdu. "
                        "Keep answers short, clear, and student-friendly. "
                        "Maximum 4 lines. "
                        "This is for a university AI project demo."
                    )
                },
                {
                    "role": "user",
                    "content": question
                }
            ]
        }

        response = requests.post(
            OLLAMA_URL,
            json=payload,
            timeout=120
        )

        print("Ollama status code:", response.status_code)
        print("Ollama raw response:", response.text)

        if response.status_code != 200:
            return "Ollama error aa raha hai. PowerShell me ollama run llama3.2:3b check karo."

        data = response.json()
        answer = data["message"]["content"].strip()

        if answer == "":
            answer = "Ollama ne empty response diya."

        print("Ollama Answer:", answer)
        return answer

    except requests.exceptions.ConnectionError:
        print("Ollama Connection Error")
        return "Ollama connect nahi ho raha. Ollama app open karo ya PowerShell me ollama serve chalao."

    except Exception as e:
        print("Ollama Error:", e)
        return "Local AI response nahi de raha. Ollama running aur model installed check karo."


# =========================
# ASSISTANT LOGIC
# =========================

def process_command(command):
    command = command.lower().strip()

    print("FINAL COMMAND:", command)

    if command == "":
        add_to_chat("❌ Jarvis: I did not hear anything.")
        speak("I did not hear anything")
        return

    add_to_chat("🧑 You: " + command)

    if "youtube" in command and not command.startswith("play"):
        answer = "Opening YouTube"
        add_to_chat("🤖 Jarvis: " + answer)
        speak(answer)
        webbrowser.open("https://www.youtube.com")

    elif "open google" in command:
        answer = "Opening Google"
        add_to_chat("🤖 Jarvis: " + answer)
        speak(answer)
        webbrowser.open("https://www.google.com")

    elif command.startswith("search"):
        query = command.replace("search", "", 1).strip()

        if query:
            answer = "Searching " + query
            add_to_chat("🤖 Jarvis: " + answer)
            speak(answer)
            webbrowser.open("https://www.google.com/search?q=" + query)
        else:
            answer = "What should I search?"
            add_to_chat("🤖 Jarvis: " + answer)
            speak(answer)

    elif command.startswith("play"):
        song = command.replace("play", "", 1).strip()

        if song:
            answer = "Playing " + song
            add_to_chat("🤖 Jarvis: " + answer)
            speak(answer)
            pywhatkit.playonyt(song)
        else:
            answer = "What should I play?"
            add_to_chat("🤖 Jarvis: " + answer)
            speak(answer)

    elif "time" in command or "clock" in command:
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        answer = "Current time is " + current_time
        add_to_chat("🤖 Jarvis: " + answer)
        speak(answer)

    elif "date" in command or "today" in command:
        current_date = datetime.datetime.now().strftime("%d %B %Y")
        answer = "Today is " + current_date
        add_to_chat("🤖 Jarvis: " + answer)
        speak(answer)

    elif "notepad" in command or "note pad" in command:
        answer = "Opening Notepad"
        add_to_chat("🤖 Jarvis: " + answer)
        speak(answer)
        os.system("notepad")

    elif "calculator" in command or "calc" in command:
        answer = "Opening Calculator"
        add_to_chat("🤖 Jarvis: " + answer)
        speak(answer)
        os.system("calc")

    elif "file explorer" in command or "open files" in command:
        answer = "Opening File Explorer"
        add_to_chat("🤖 Jarvis: " + answer)
        speak(answer)
        os.system("explorer")

    elif "stop wake mode" in command or "stop listening" in command:
        stop_wake_mode()
        answer = "Wake mode stopped"
        add_to_chat("🤖 Jarvis: " + answer)
        speak(answer)

    elif "stop" in command or "exit" in command or "close jarvis" in command:
        answer = "Goodbye"
        add_to_chat("🤖 Jarvis: " + answer)
        speak(answer)
        app.after(500, on_close)

    else:
        answer = ask_ollama(command)
        add_to_chat("🤖 Jarvis:\n" + answer)
        speak(answer)


# =========================
# WAKE WORD MODE
# =========================

def is_wake_word(text):
    wake_words = [
        "hey jarvis",
        "hi jarvis",
        "hello jarvis",
        "ok jarvis",
        "jarvis",
        "hey service",
        "hey jervis",
        "hi jervis",
        "hello jervis"
    ]

    for word in wake_words:
        if word in text:
            return True

    return False


def wake_word_loop():
    global wake_mode

    add_to_chat("✅ Wake mode started automatically. Say: hey jarvis")
    update_status("Wake mode ON")
    update_command("Waiting for: hey jarvis")

    while wake_mode:
        update_status("Waiting for wake word...")
        update_command('Say: "hey jarvis"')

        heard = recognize_audio(timeout=5, phrase_time_limit=4)

        if not wake_mode:
            break

        if heard:
            print("Wake check heard:", heard)
            update_command("Heard: " + heard)

        if is_wake_word(heard):
            add_to_chat("🎙 Wake word detected: " + heard)
            update_status("Wake word detected")

            speak("Yes, I am listening")

            command = listen_for_command()

            process_command(command)

            time.sleep(0.8)

    update_status("Wake mode OFF")
    update_command("Wake mode stopped")
    add_to_chat("🛑 Wake mode stopped.")


def start_wake_mode():
    global wake_mode

    if wake_mode:
        return

    wake_mode = True
    wake_button.configure(text="Stop Wake Mode")

    thread = threading.Thread(target=wake_word_loop)
    thread.daemon = True
    thread.start()


def stop_wake_mode():
    global wake_mode

    wake_mode = False
    wake_button.configure(text="Start Wake Mode")


def toggle_wake_mode():
    if wake_mode:
        stop_wake_mode()
    else:
        start_wake_mode()


# =========================
# BUTTON FUNCTIONS
# =========================

def start_single_command():
    listen_button.configure(state="disabled", text="Listening...")
    update_status("Starting voice recognition...")
    update_command("")

    command = listen_for_command()

    process_command(command)

    app.after(
        0,
        lambda: listen_button.configure(
            state="normal",
            text="Listen Once"
        )
    )

    update_status("Ready...")


def start_single_command_thread():
    thread = threading.Thread(target=start_single_command)
    thread.daemon = True
    thread.start()


def run_typed_command():
    command = command_entry.get().strip()

    if command == "":
        update_command("Type a command first")
        return

    command_entry.delete(0, "end")
    update_command("Typed command: " + command)

    thread = threading.Thread(target=lambda: process_command(command))
    thread.daemon = True
    thread.start()


# =========================
# GUI DESIGN
# =========================

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.geometry("1020x760")
app.title("MBA AI Assistant - Auto Wake Jarvis")
app.resizable(False, False)

main_frame = ctk.CTkFrame(app, corner_radius=25)
main_frame.pack(padx=25, pady=25, fill="both", expand=True)

title_label = ctk.CTkLabel(
    main_frame,
    text="JARVIS LOCAL AI ASSISTANT",
    font=("Arial", 34, "bold")
)
title_label.pack(pady=(18, 5))

subtitle_label = ctk.CTkLabel(
    main_frame,
    text='Auto Wake Word: "Hey Jarvis" + Ollama Local AI',
    font=("Arial", 16)
)
subtitle_label.pack(pady=(0, 5))

orb_label = ctk.CTkLabel(
    main_frame,
    text="●",
    font=("Arial", 85)
)
orb_label.pack(pady=0)

status_label = ctk.CTkLabel(
    main_frame,
    text="Ready...",
    font=("Arial", 20, "bold")
)
status_label.pack(pady=(0, 5))

command_label = ctk.CTkLabel(
    main_frame,
    text='Wake mode auto-start hai. Bas bolo: "hey jarvis"',
    font=("Arial", 15),
    wraplength=900
)
command_label.pack(pady=(0, 8))

button_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
button_frame.pack(pady=5)

wake_button = ctk.CTkButton(
    button_frame,
    text="Stop Wake Mode",
    font=("Arial", 17, "bold"),
    width=220,
    height=45,
    corner_radius=20,
    command=toggle_wake_mode
)
wake_button.grid(row=0, column=0, padx=8)

listen_button = ctk.CTkButton(
    button_frame,
    text="Listen Once",
    font=("Arial", 17, "bold"),
    width=160,
    height=45,
    corner_radius=20,
    command=start_single_command_thread
)
listen_button.grid(row=0, column=1, padx=8)

clear_button = ctk.CTkButton(
    button_frame,
    text="Clear Chat",
    font=("Arial", 17, "bold"),
    width=140,
    height=45,
    corner_radius=20,
    command=clear_chat
)
clear_button.grid(row=0, column=2, padx=8)

input_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
input_frame.pack(pady=(12, 8))

command_entry = ctk.CTkEntry(
    input_frame,
    width=650,
    height=42,
    font=("Arial", 15),
    placeholder_text="Type command here if voice does not work..."
)
command_entry.grid(row=0, column=0, padx=8)

send_button = ctk.CTkButton(
    input_frame,
    text="Send",
    width=100,
    height=42,
    font=("Arial", 15, "bold"),
    command=run_typed_command
)
send_button.grid(row=0, column=1, padx=8)

chat_box = ctk.CTkTextbox(
    main_frame,
    width=900,
    height=310,
    corner_radius=15,
    font=("Arial", 15)
)
chat_box.pack(pady=(8, 8))
chat_box.configure(state="disabled")

hint_label = ctk.CTkLabel(
    main_frame,
    text='GUI open hote hi wake mode ON hota hai. Say "hey jarvis", then command.',
    font=("Arial", 13),
    wraplength=900
)
hint_label.pack(pady=(2, 0))


# =========================
# ANIMATION + STARTUP
# =========================

pulse = 0

def animate_orb():
    global pulse

    pulse += 0.12
    size = int(82 + 16 * math.sin(pulse))

    orb_label.configure(font=("Arial", size))

    app.after(35, animate_orb)


def on_close():
    global wake_mode

    wake_mode = False

    try:
        voice_queue.put(None)
    except:
        pass

    app.destroy()


def start_voice_worker_and_wake():
    voice_thread = threading.Thread(target=voice_worker)
    voice_thread.daemon = True
    voice_thread.start()

    start_wake_mode()


animate_orb()
clear_chat()

app.protocol("WM_DELETE_WINDOW", on_close)

print("Jarvis Auto Wake GUI started successfully.")
print("Using Ollama model:", OLLAMA_MODEL)
print('Wake word is: "hey jarvis"')
print("Voice queue enabled. Every reply should speak.")

app.after(1000, start_voice_worker_and_wake)

app.mainloop()