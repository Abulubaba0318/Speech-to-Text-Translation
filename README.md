# Real-Time Speech-to-Text (STT) Project

This project implements a real-time Speech-to-Text application using the **Vosk** offline speech recognition toolkit. It provides two ways to use the application: a modern Web Interface and a lightweight Console/Terminal version.

## Features

*   **Offline Recognition**: Uses the Vosk model, so no internet connection is required for transcription.
*   **Real-Time Transcription**: Converts speech to text instantly as you speak.
*   **Two Modes**:
    *   **Web Interface (`app.py`)**: A user-friendly GUI built with Gradio.
    *   **Console Tool (`stt.py`)**: A terminal-based script that includes noise filtering and can optionally type text directly into other applications.

## Prerequisites

*   Python 3.x installed.
*   A working microphone.

## Installation

1.  **Clone or Download** this repository to your local machine.
2.  **Install Dependencies**:
    Open your terminal or command prompt in the project folder and run:
    ```bash
    pip install -r requirement.text
    ```
    *Note: The requirements file is named `requirement.text` in this project.*

## Usage

### 1. Web Interface (Gradio)
This launches a local web server with a clean UI.

1.  Run the script:
    ```bash
    python app.py
    ```
2.  A URL (usually `http://127.0.0.1:7860`) will appear in the terminal. Open it in your browser.
3.  Click **"Start Transcription"** and start speaking.

### 2. Console Application
This runs directly in your terminal and includes advanced features like bandpass noise filtering.

1.  Run the script:
    ```bash
    python stt.py
    ```
2.  Start speaking. The text will appear in the terminal.
3.  **Optional**: To enable "typing" mode (where it types what you say into any active window), edit `stt.py` and set `WRITE_TO_KEYBOARD = True`.

## Project Structure

*   `app.py`: Main entry point for the Web Interface.
*   `stt.py`: Main entry point for the Console Application.
*   `vosk-model-small-en-us-0.15`: The offline language model used for recognition.
*   `requirement.text`: List of Python dependencies.
