# JARVIS – AI Virtual Assistant using Python and Ollama

An intelligent AI-powered Virtual Assistant inspired by JARVIS, built with Python and integrated with Ollama for local Large Language Model (LLM) inference. The assistant can understand voice commands, perform desktop automation tasks, answer general questions, and interact with users through both voice and text interfaces.

This project demonstrates the practical implementation of Natural Language Processing (NLP), Intelligent Agents, Speech Recognition, and Local AI Models to create a smart desktop assistant capable of human-computer interaction.

---

## 🚀 Features

### 🎙️ Voice Interaction

* Speech-to-text command recognition
* Wake-word activation using **"Hey Jarvis"**
* Text command support as an alternative input method

### 🔊 Voice Responses

* Human-like voice output using Windows Text-to-Speech (TTS)
* Real-time spoken responses and feedback

### 🖥️ Desktop Automation

* Open YouTube
* Open Google
* Launch Notepad
* Launch Calculator
* Open File Explorer
* Play YouTube videos
* Tell the current date and time

### 🤖 AI-Powered Question Answering

* Integration with **Ollama Local LLM**
* Answers general knowledge questions
* Provides explanations and conversational responses
* Runs locally without relying on cloud-based AI APIs

### 🎨 Modern User Interface

* Built using **CustomTkinter**
* Animated graphical interface
* Displays commands and AI responses in real time

---

## 🏗️ Technologies Used

| Technology                   | Purpose                          |
| ---------------------------- | -------------------------------- |
| Python                       | Core programming language        |
| CustomTkinter                | Graphical User Interface (GUI)   |
| SpeechRecognition            | Voice command recognition        |
| PyAudio                      | Microphone input support         |
| PyWhatKit                    | YouTube automation               |
| Requests                     | Communication with Ollama API    |
| Ollama                       | Local Large Language Model (LLM) |
| Windows Text-to-Speech (TTS) | Voice output generation          |

---

## 🧠 AI Concepts Implemented

This project incorporates several Artificial Intelligence concepts:

* **Natural Language Processing (NLP)** for understanding spoken commands.
* **Speech Recognition** for converting voice input into text.
* **Intelligent Agent Architecture** for receiving inputs and performing autonomous actions.
* **Chatbot Systems** for interactive question answering.
* **Local Large Language Models (LLMs)** through Ollama for generating intelligent responses.

---

## ⚙️ How It Works

1. The user activates the assistant by saying **"Hey Jarvis"**.
2. The assistant listens to the user's command through the microphone.
3. Speech is converted into text using Speech Recognition.
4. If the command is a predefined task, the assistant executes it directly.
5. If the command is a general question, the query is sent to the Ollama local AI model.
6. The generated response is displayed in the GUI and spoken back to the user.

---

## 💬 Example Commands

```text
Hey Jarvis, what is the time?
Hey Jarvis, open YouTube.
Hey Jarvis, open Notepad.
Hey Jarvis, play a song.
Hey Jarvis, explain Artificial Intelligence.
Hey Jarvis, what is Machine Learning?
```

---

## 📂 Project Structure

```text
JARVIS-AI-Virtual-Assistant/
│
├── main.py
├── gui/
├── assets/
├── screenshots/
├── requirements.txt
├── README.md
├── .gitignore
└── modules/
```

---

## 📸 Screenshots

Add screenshots of:

* Main GUI Interface
* Voice Command Recognition
* AI Response Window
* Desktop Automation Actions

Store images inside the `screenshots/` folder and reference them here.

---

## 🔧 Installation

### Clone the Repository

```bash
git clone https://github.com/your-username/JARVIS-AI-Virtual-Assistant.git
cd JARVIS-AI-Virtual-Assistant
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Install Ollama

Download and install Ollama from:

https://ollama.com

Pull your preferred model:

```bash
ollama pull llama3
```

### Run the Application

```bash
python main.py
```

---

## 🎯 Learning Outcomes

Through this project, I gained practical experience in:

* Natural Language Processing (NLP)
* Speech Recognition Systems
* Local Large Language Models (LLMs)
* Desktop Automation with Python
* GUI Development using CustomTkinter
* Intelligent Agent Design
* Human-Computer Interaction (HCI)
* API Integration and System Design

---

## 👨‍💻 Author

**Hassan Abdullah Khan**

Full-Stack Web Developer | Python Developer | AI Enthusiast

* MERN Stack
* Python & Automation
* Artificial Intelligence & LLM Applications
* Building scalable and intelligent software solutions
