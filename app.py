import subprocess
import speech_recognition as sr
from flask import Flask, render_template, request
import json
import threading

app = Flask(__name__)

def listen_for_commands():
    r = sr.Recognizer()
    mic = sr.Microphone()

    with mic as source:
        r.adjust_for_ambient_noise(source)

    print("Listening for commands...")

    while True:
        with mic as source:
            audio = r.listen(source)
        try:
            command = r.recognize_google(audio)
            print("Command:", command)
            if "mouse" in command.lower():
                subprocess.Popen(['python', 'vrmouse.py'])
            elif "keyboard" in command.lower():
                subprocess.Popen(['python', 'vrkeyboard.py'])
            elif "character" in command.lower():
                subprocess.Popen(['python', 'testing.py'])
            elif "voice" in command.lower():
                subprocess.Popen(['python', 'voicerecognition.py'])
            else:
                print("Unknown command:", command)
        except sr.UnknownValueError:
            print("Speech Recognition could not understand audio")
        except sr.RequestError as e:
            print("Could not request results from Speech Recognition service:", e)

def get_hyperlinks(letter):
    try:
        with open("reference.json", "r") as f:
            data = json.load(f)
            return data.get(letter)
    except Exception as e:
        print("An error occurred while getting the hyperlink:", e)
        return None

@app.route('/')
def index():
    return render_template('index.html')


@app.route('/ai_mouse')
def ai_mouse():
    subprocess.Popen(['python', 'vrmouse.py'])
    return "AI Mouse Script Running"

@app.route('/ai_keyboard')
def ai_keyboard():
    subprocess.Popen(['python', 'vrkeyboard.py'])
    return "AI Keyboard Script Running"

@app.route('/ai_char_ui')
def ai_char_ui():
    subprocess.Popen(['python', 'testing.py'])
    return "AI Character-Based UI Script Running"

@app.route('/update_hyperlink', methods=['GET', 'POST'])
def update_hyperlink():
    if request.method == 'POST':
        letter = request.form['letter']
        hyperlink = request.form['hyperlink']
        try:
            with open("reference.json", "r") as f:
                data = json.load(f)
            if letter in data:
                data[letter] = hyperlink
                with open("reference.json", "w") as f:
                    json.dump(data, f)
                return "Hyperlink updated successfully."
            else:
                return "Letter not found."
        except Exception as e:
            return f"An error occurred while updating the hyperlink: {e}"
    else:
        return render_template('update_hyperlink.html')

@app.route('/get_hyperlink', methods=['GET', 'POST'])
def get_hyperlink():
    if request.method == 'POST':
        letter = request.form['letter']
        hyperlink = get_hyperlinks(letter)
        if hyperlink:
            return render_template('get_hyperlink.html', hyperlink=hyperlink)
        else:
            return render_template('get_hyperlink.html', error="Letter not found")
    else:
        return render_template('get_hyperlink.html')

@app.route('/voice_ui')
def voice_ui():
    subprocess.Popen(['python', 'voicerecognition.py'])
    return "Voice-Based UI Script Running"

@app.route('/voice_control')
def voice_control():
    # Start voice listening in a background thread so Flask doesn't block
    threading.Thread(target=listen_for_commands, daemon=True).start()
    return "Voice Control Listening Started"

if __name__ == '__main__':
    app.run(debug=True)