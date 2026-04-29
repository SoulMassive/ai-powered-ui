import speech_recognition as sr
import pyttsx3
import pywhatkit
import datetime
import wikipedia
import pyjokes
import webbrowser
from AppOpener import open as op
from AppOpener import close
import sys

# Initialize the recognizer
r = sr.Recognizer()
engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)

# List of app names
items = ['CALCULATOR', 'CAMERA', 'NOTEPAD', 'VLC MEDIA PLAYER', 'CHROME', 'EDGE', 'BRAVE BROWSER', 'PYCHARM COMMUNITY EDITION', 'WHATSAPP', 'WORD', 'EXCEL', 'POWERPOINT', 'ZOOM', 'WINDOWS POWERSHELL', 'VISUAL STUDIO CODE', 'XAMPP CONTROL PANEL', 'ANDROID STUDIO']  # You can expand this

def talk(text):
    engine.say(text)
    engine.runAndWait()

def process_command(command):
    command = command.lower()
    if 'play' in command:
        song = command.replace('play', '')
        talk('Playing ' + song)
        pywhatkit.playonyt(song)

    elif 'time' in command:
        time = datetime.datetime.now().strftime('%I:%M %p')
        talk('Current time is ' + time)

    elif 'search' in command:
        person = command.replace('search', '')
        info = wikipedia.summary(person, 1)
        print(info)
        talk(info)

    elif 'date' in command:
        talk('Sorry, I have a headache.')

    elif 'are you single' in command:
        talk('I am in a relationship with WiFi.')

    elif 'joke' in command:
        talk(pyjokes.get_joke())

    elif "open" in command:
        keyword = command[5:].strip().upper()
        if keyword in items:
            talk('Opening ' + keyword)
            op(keyword)
        else:
            talk(f"Searching for {keyword}")
            search_query = f"{keyword} app open"
            webbrowser.open(f"https://www.google.com/search?q={search_query}")

    elif "close" in command:
        keyword = command[6:].strip().upper()
        talk('Closing ' + keyword)
        close(keyword)

# Main loop
while True:
    command = ""  # Default in case recognition fails
    try:
        with sr.Microphone() as source:
            print("Listening...")
            audio = r.listen(source)
        print("Recognizing...")
        command = r.recognize_google(audio)
        print("Command:", command)
        process_command(command)

        if "exit" in command.lower():
            talk("Goodbye!")
            sys.exit()

    except sr.UnknownValueError:
        print("Sorry, I didn't understand that.")
    except sr.RequestError:
        print("Sorry, my speech service is currently unavailable.")
