# Normal - Jarvis
🤖 Jarvis — Python Voice Assistant

Version: v1.001
Language: Python 3.14

Jarvis is a Python-based voice assistant designed to understand voice commands, perform basic browser actions, and answer general questions using Google Gemini AI.

✨ Features

- Voice-based command input.
- Speech-to-text functionality.
- AI-based voice input correction.
- Opens Google and YouTube through voice commands.
- Plays songs on YouTube.
- Answers general questions using Google Gemini AI.
- Uses Object-Oriented Programming (OOP).

🛠️ Technologies Used

- Python 3.14
- SoundDevice
- Google Gemini AI
- Object-Oriented Programming (OOP)

📂 Project Structure

Jarvis/
│
├── main.py
├── check2.py
├── soundcorrection.py
├── ai_handle.py
├── AI.env
├── requirements.txt
└── README.md

📌 Core Modules

File| Purpose
"main.py"| Main program, command processing and execution.
"check2.py"| Handles audio input and speech-to-text.
"soundcorrection.py"| Corrects and improves voice input using Gemini AI.
"ai_handle.py"| Handles general questions using Gemini AI.
"AI.env"| Stores API configuration and credentials.
"requirements.txt"| Contains project dependencies.

🎙️ Supported Voice Commands

Jarvis currently supports the following commands:

Voice Command| Action
"Play a Song"| Plays a song on YouTube.
"Open Google"| Opens Google in the browser.
"Open YouTube"| Opens YouTube in the browser.

🤖 AI Question Handling

For general questions or queries that don't match the supported commands, Jarvis uses Google Gemini AI to generate concise 1–2 line answers.

After answering, Jarvis resumes listening for the next command.

Execution Behaviour:

- Supported action commands → Execute the task and end the current execution.
- General questions → Generate an AI response and resume listening.

⚙️ Installation & Setup

1. Clone the repository

git clone YOUR_REPOSITORY_LINK

2. Open the project folder

cd Jarvis

3. Create a virtual environment

python -m venv .venv

4. Activate the virtual environment (Windows)

.venv\Scripts\activate

5. Install dependencies

pip install -r requirements.txt

6. Configure Gemini API

Add your Gemini API key and required configuration to "AI.env" using the variable names expected by the project.

7. Run Jarvis

python main.py

🎧 Audio Compatibility Notice

Jarvis is designed to work with a laptop's built-in microphone and speakers without requiring external earphones or headphones.

Using external audio devices may cause compatibility issues due to different microphone indices and device configurations.

For the intended experience, use your laptop's built-in audio devices.

⚠️ Disclaimer

Jarvis is an independently developed project intended for educational and experimental purposes.

The developer is not responsible for errors, compatibility issues, or unexpected behaviour arising from individual system configurations, dependency versions, API settings, or improper usage.

Users are responsible for their own setup and use of this project. Use it at your own discretion.

Security Note: Never upload private API keys or credentials to GitHub. Keep "AI.env" private and add it to ".gitignore".