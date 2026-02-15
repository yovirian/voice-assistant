import sounddevice as sd
import numpy as np
import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import wikipedia
import tempfile
import soundfile as sf

# Initialize text-to-speech
engine = pyttsx3.init()
engine.setProperty('rate', 170)

def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()

# Record audio without PyAudio
def record_audio(duration=5, fs=44100):
    print("Listening...")
    recording = sd.rec(int(duration * fs), samplerate=fs, channels=1)
    sd.wait()

    # Save temporary file
    temp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".wav")
    sf.write(temp_file.name, recording, fs)
    return temp_file.name

# Convert speech to text
def listen():
    r = sr.Recognizer()
    audio_file = record_audio()

    with sr.AudioFile(audio_file) as source:
        audio = r.record(source)

    try:
        command = r.recognize_google(audio)
        print("You said:", command)
        return command.lower()
    except:
        speak("Sorry, I didn't understand")
        return ""

# Functions
def tell_time():
    time = datetime.datetime.now().strftime("%I:%M %p")
    speak(f"The time is {time}")

def tell_date():
    date = datetime.datetime.now().strftime("%B %d, %Y")
    speak(f"Today is {date}")

def search_web(query):
    speak(f"Searching for {query}")
    webbrowser.open(f"https://www.google.com/search?q={query}")

def search_wikipedia(query):
    try:
        result = wikipedia.summary(query, sentences=2)
        speak(result)
    except:
        speak("No information found")

# Command handler
def handle_command(command):
    if "hello" in command:
        speak("Hello! How can I help you?")

    elif "time" in command:
        tell_time()

    elif "date" in command:
        tell_date()

    elif "search" in command:
        query = command.replace("search", "")
        search_web(query)

    elif "wikipedia" in command:
        query = command.replace("wikipedia", "")
        search_wikipedia(query)

    elif "exit" in command or "stop" in command:
        speak("Goodbye")
        return False

    else:
        speak("Command not recognized")

    return True

# Main loop
def run_assistant():
    speak("Voice assistant started")
    running = True

    while running:
        command = listen()
        if command:
            running = handle_command(command)

if __name__ == "__main__":
    run_assistant()
