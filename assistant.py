import speech_recognition as sr
import webbrowser
from datetime import datetime
from gtts import gTTS
import pygame
import os

# Initialize pygame mixer
pygame.mixer.init()

# Speak function
def speak(text):
    print("Sonu:", text)
    
    tts = gTTS(text=text, lang='en')
    filename = "voice.mp3"
    tts.save(filename)

    pygame.mixer.music.load(filename)
    pygame.mixer.music.play()

    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)

    pygame.mixer.music.unload()
    os.remove(filename)

# Listen function
def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.adjust_for_ambient_noise(source, duration=1)
        try:
            audio = r.listen(source, timeout=10, phrase_time_limit=7)
        except:
            return ""

    try:
        command = r.recognize_google(audio)
        print("You said:", command)
        return command.lower()
    except:
        return ""

# Start assistant
speak("Hello, I am Sonu. How can I help you?")

while True:
    command = listen()

    if command == "":
        continue

    # STOP command
    if "stop" in command or "exit" in command:
        speak("Goodbye")
        break

    # YouTube
    elif "youtube" in command:
        speak("Opening YouTube")
        webbrowser.open("https://youtube.com")

    # Time
    elif "time" in command:
        current_time = datetime.now().strftime("%H:%M")
        speak("The time is " + current_time)

    # Write Notes
    elif "write note" in command:
        speak("What should I write?")
        note = listen()
        with open("notes.txt", "a") as f:
            f.write(note + "\n")
        speak("Note saved")

    # Read Notes
    elif "read notes" in command:
        try:
            with open("notes.txt", "r") as f:
                notes = f.read()
                speak(notes)
        except:
            speak("No notes found")

    # Google Search
    elif "search" in command:
        speak("What should I search?")
        query = listen()
        webbrowser.open(f"https://www.google.com/search?q={query}")

    # Open Apps
    elif "open notepad" in command:
        speak("Opening Notepad")
        os.system("notepad")

    elif "open calculator" in command:
        speak("Opening Calculator")
        os.system("calc")

    elif "open chrome" in command:
        speak("Opening Chrome")
        os.system("start chrome")

    # Open Folder
    elif "open folder" in command:
        speak("Opening your folder")
        os.startfile("C:\\Users\\SANTANU DAS\\OneDrive\\Desktop")

    # Play Music
    elif "music" in command:
        speak("Playing music")
        music_folder = "C:\\Users\\SANTANU DAS\\Music"
        songs = os.listdir(music_folder)
        if songs:
            os.startfile(os.path.join(music_folder, songs[0]))
        else:
            speak("No music found")

    # Hello
    elif "hello" in command:
        speak("Hello, I am Sonu, your assistant")

    # Default
    else:
        speak("Sorry, I did not understand that")