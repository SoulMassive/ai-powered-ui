# AI-Based Multi-Modal UI Control System

A comprehensive AI-driven interface that enables computer control through hand gestures, virtual keyboards, character recognition, and voice commands. This project integrates Computer Vision (MediaPipe, OpenCV, TensorFlow) and Speech Recognition to provide a seamless touchless experience.

## 🚀 Features

### 1. AI Mouse Control
- **Gesture-Based Navigation:** Control your mouse cursor using hand movements detected via webcam.
- **Clicking & Scrolling:** Perform clicks and navigation tasks with specific finger gestures.

### 2. AI Virtual Keyboard
- **Touchless Typing:** A virtual keyboard overlay that allows users to type by hovering or clicking with hand gestures.
- **Hand Tracking:** Uses `cvzone` and `MediaPipe` for high-precision hand detection.

### 3. Character-Based UI Interaction
- **Hand Sign Recognition:** Recognizes characters (A-Z) from hand signs using a trained Keras model.
- **Action Mapping:** Map specific characters to open hyperlinks or trigger applications via `reference.json`.

### 4. Voice-Controlled Assistant
- **Speech-to-Action:** Launch applications (e.g., "Open Chrome"), search the web, or get information using voice commands.
- **Multitasking:** Runs in the background and listens for specific keywords like "mouse", "keyboard", "character", or "voice".

---

## 🛠️ Tech Stack

- **Frontend:** Flask (Web-based control dashboard)
- **Computer Vision:** OpenCV, MediaPipe, cvzone
- **Deep Learning:** TensorFlow/Keras (Model classification)
- **Voice Recognition:** SpeechRecognition, Pyttsx3, PyWhatKit
- **Automation:** PyAutoGUI, Pynput, AppOpener

---

## 📋 Prerequisites

- **Python 3.9+**
- **Webcam** (for gesture/character recognition)
- **Microphone** (for voice commands)
- **Windows OS** (optimized for Windows paths and commands)

---

## ⚙️ Installation

1. **Clone the Repository:**
   ```bash
   git clone https://github.com/SoulMassive/ai-based-ui.git
   cd ai-based-ui
   ```

2. **Create a Virtual Environment (Recommended):**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use: venv\Scripts\activate
   ```

3. **Install Dependencies:**
   You can install both Python and Node.js dependencies using the provided script:
   ```bash
   .\download_modules.bat
   ```
   *Or manually:*
   ```bash
   pip install -r requirements.txt
   npm install
   ```

---

## 🖥️ Usage

1. **Start the Project:**
   Using npm:
   ```bash
   npm start
   ```
   *Or directly:*
   ```bash
   python app.py
   ```
2. **Access the Dashboard:**
   Open your browser and navigate to `http://127.0.0.1:5000`.

3. **Modules:**
   - **AI Mouse:** Launch from the dashboard or say "mouse" if voice control is active.
   - **AI Keyboard:** Launch from the dashboard or say "keyboard".
   - **Character UI:** Launch from the dashboard or say "character". Use hand signs to trigger mapped links.
   - **Voice Control:** Click "Start Voice Listening" on the dashboard to enable background command listening.

---

## 📂 Project Structure

```text
├── app.py                # Main Flask application & Voice listener
├── handtracker.py        # Core Hand tracking logic
├── htm.py                # Hand Tracking Module helper
├── vrmouse.py            # AI Mouse implementation
├── vrkeyboard.py         # AI Virtual Keyboard implementation
├── testing.py            # AI Character-based UI logic
├── voicerecognition.py   # Voice control assistant
├── keras_model.h5        # Trained model for character recognition
├── labels.txt            # Labels for the Keras model (A-Z)
├── reference.json        # Mapping of characters to hyperlinks/actions
├── templates/            # HTML templates for the Flask UI
└── requirements.txt      # List of Python dependencies
```

---

## 🛠️ Configuration

- **Action Mapping:** You can modify `reference.json` to change which character triggers which URL.
- **Custom Voice Commands:** Edit `listen_for_commands` in `app.py` or `voicerecognition.py` to add new voice triggers.

## 📄 License
This project is for educational and experimental purposes.
