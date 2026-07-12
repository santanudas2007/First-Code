import tkinter as tk
from tkinter import scrolledtext
import speech_recognition as sr
import pyttsx3
import webbrowser
from datetime import datetime
import os
import pyautogui
import time

# =========================
# VOICE ENGINE
# =========================
engine = pyttsx3.init()

# =========================
# SPEAK FUNCTION
# =========================
def speak(text):
    chat_box.insert(tk.END, "Sonu: " + text + "\n")
    chat_box.yview(tk.END)

    engine.say(text)
    engine.runAndWait()

# =========================
# LISTEN FUNCTION
# =========================
def listen():

    r = sr.Recognizer()

    with sr.Microphone() as source:

        chat_box.insert(tk.END, "Listening...\n")
        chat_box.yview(tk.END)

        root.update()

        r.adjust_for_ambient_noise(source)

        try:
            audio = r.listen(source, timeout=5)

            command = r.recognize_google(audio)

            chat_box.insert(tk.END, "You: " + command + "\n")
            chat_box.yview(tk.END)

            return command.lower()

        except:
            return ""

# =========================
# MEMORY FUNCTIONS
# =========================
def save_memory(data):

    with open("memory.txt", "w") as f:
        f.write(data)

def read_memory():

    try:
        with open("memory.txt", "r") as f:
            return f.read()

    except:
        return ""

# =========================
# COMMAND PROCESSOR
# =========================
def process_command(command):

    if command == "":
        return

    # =====================
    # STOP
    # =====================
    if "stop" in command or "exit" in command:

        speak("Goodbye")

        root.quit()

    # =====================
    # TIME
    # =====================
    elif "time" in command:

        current_time = datetime.now().strftime("%H:%M")

        speak("The time is " + current_time)

    # =====================
    # OPEN CHROME
    # =====================
    elif "open chrome" in command:

        speak("Opening Chrome")

        chrome_path = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

        os.startfile(chrome_path)

    # =====================
    # SEARCH IN CHROME
    # =====================
    elif "search" in command:

        query = command.replace("search", "").strip()

        if query == "":

            speak("What should I search?")

            query = listen()

        speak("Searching " + query)

        chrome_path = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

        os.system(f'"{chrome_path}" "https://www.google.com/search?q={query}"')

    # =====================
    # OPEN YOUTUBE
    # =====================
    elif "youtube" in command:

        speak("Opening YouTube")

        chrome_path = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

        os.system(f'"{chrome_path}" "https://youtube.com"')

    # =====================
    # OPEN WHATSAPP APP
    # =====================
    elif "open whatsapp" in command:

        speak("Opening WhatsApp")

        whatsapp_path = r"C:\Users\SANTANU DAS\AppData\Local\WhatsApp\WhatsApp.exe"

        os.startfile(whatsapp_path)

    # =====================
    # SEND WHATSAPP MESSAGE
    # =====================
    elif "send message" in command:

        message = command.replace("send message", "").strip()

        speak("Sending message")

        time.sleep(5)

        pyautogui.write(message)

        pyautogui.press("enter")

    # =====================
    # WRITE NOTE
    # =====================
    elif "write note" in command or "note" in command:

        speak("What should I write?")

        note = listen()

        with open("notes.txt", "a") as f:
            f.write(note + "\n")

        speak("Note saved")

    # =====================
    # READ NOTES
    # =====================
    elif "read note" in command or "read notes" in command:

        try:

            with open("notes.txt", "r") as f:

                notes = f.read()

                speak(notes)

        except:

            speak("No notes found")

    # =====================
    # MUSIC
    # =====================
    elif "music" in command:

        speak("Playing music")

        music_folder = r"C:\Users\SANTANU DAS\Music"

        songs = os.listdir(music_folder)

        if songs:

            os.startfile(os.path.join(music_folder, songs[0]))

        else:

            speak("No music found")

    # =====================
    # OPEN NOTEPAD
    # =====================
    elif "notepad" in command:

        speak("Opening Notepad")

        os.system("notepad")

    # =====================
    # OPEN CALCULATOR
    # =====================
    elif "calculator" in command:

        speak("Opening Calculator")

        os.system("calc")

    # =====================
    # OPEN DESKTOP FOLDER
    # =====================
    elif "open folder" in command:

        speak("Opening Folder")

        os.startfile(r"C:\Users\SANTANU DAS\OneDrive\Desktop")

    # =====================
    # MEMORY SYSTEM
    # =====================
    elif "my name is" in command:

        name = command.replace("my name is", "").strip()

        save_memory(name)

        speak("Okay, I will remember your name")

    elif "what is my name" in command:

        name = read_memory()

        if name != "":

            speak("Your name is " + name)

        else:

            speak("I do not know your name yet")

    # =====================
    # HELLO
    # =====================
    elif "hello" in command:

        speak("Hello, I am Sonu, your assistant")

    # =====================
    # UNKNOWN COMMAND
    # =====================
    else:

        speak("Sorry, I did not understand")

# =========================
# WAKE WORD SYSTEM
# =========================
def run_voice():

    while True:

        command = listen()

        if command == "":
            continue

        # Wake word
        if "sonu" in command:

            command = command.replace("sonu", "").strip()

            if command == "":

                speak("Yes?")

                continue

            process_command(command)

# =========================
# TEXT COMMAND
# =========================
def send_text():

    command = entry.get().lower()

    entry.delete(0, tk.END)

    chat_box.insert(tk.END, "You: " + command + "\n")

    process_command(command)

# =========================
# GUI
# =========================
root = tk.Tk()

root.title("SONU AI ASSISTANT")

root.geometry("500x650")

root.configure(bg="#1e1e1e")

# =========================
# TITLE
# =========================
title = tk.Label(
    root,
    text="SONU AI",
    font=("Arial", 24, "bold"),
    fg="white",
    bg="#1e1e1e"
)

title.pack(pady=10)

# =========================
# CHAT BOX
# =========================
chat_box = scrolledtext.ScrolledText(
    root,
    height=20,
    width=55,
    bg="#2b2b2b",
    fg="white",
    font=("Arial", 10)
)

chat_box.pack(pady=10)

# =========================
# ENTRY BOX
# =========================
entry = tk.Entry(
    root,
    width=40,
    font=("Arial", 12)
)

entry.pack(pady=5)

# =========================
# SEND BUTTON
# =========================
send_btn = tk.Button(
    root,
    text="Send",
    command=send_text,
    bg="#2196F3",
    fg="white",
    width=20
)

send_btn.pack(pady=5)

# =========================
# VOICE BUTTON
# =========================
voice_btn = tk.Button(
    root,
    text="🎤 Start Listening",
    command=run_voice,
    bg="#4CAF50",
    fg="white",
    width=20
)

voice_btn.pack(pady=10)

# =========================
# EXIT BUTTON
# =========================
exit_btn = tk.Button(
    root,
    text="❌ Exit",
    command=root.quit,
    bg="#f44336",
    fg="white",
    width=20
)

exit_btn.pack(pady=5)

# =========================
# START
# =========================
speak("Hello, I am Sonu. Ready to help you.")

root.mainloop()