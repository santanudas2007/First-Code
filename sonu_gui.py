import tkinter as tk
from tkinter import scrolledtext
import speech_recognition as sr
import pyttsx3
import webbrowser
from datetime import datetime
import os
import pyautogui
import time

engine = pyttsx3.init()

def speak(text):
    chat_box.insert(tk.END, "Sonu: " + text + "\n")
    chat_box.yview(tk.END)
    engine.say(text)
    engine.runAndWait()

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

def process_command(command):
    if command == "":
        return

    if "stop" in command:
        speak("Goodbye")
        root.quit()

    elif "time" in command:
        speak("The time is " + datetime.now().strftime("%H:%M"))

    elif "youtube" in command:
        speak("Opening YouTube")
        webbrowser.open("https://youtube.com")

    elif "search" in command:
        speak("What should I search?")
        query = listen()
        webbrowser.open(f"https://www.google.com/search?q={query}")

    elif "write note" in command or "note" in command:
        speak("What should I write?")
        note = listen()
        with open("notes.txt", "a") as f:
            f.write(note + "\n")
        speak("Note saved")

    elif "read" in command:
        try:
            with open("notes.txt", "r") as f:
                speak(f.read())
        except:
            speak("No notes found")

    elif "music" in command:
        speak("Playing music")
        music_folder = "C:\\Users\\SANTANU DAS\\Music"
        songs = os.listdir(music_folder)
        if songs:
            os.startfile(os.path.join(music_folder, songs[0]))
        else:
            speak("No music found")

    elif "notepad" in command:
        speak("Opening Notepad")
        os.system("notepad")

    elif "calculator" in command:
        speak("Opening Calculator")
        os.system("calc")

    elif "chrome" in command:
        speak("Opening Chrome")
        os.system("start chrome")

    elif "open folder" in command:
        speak("Opening your folder")
        os.startfile("C:\\Users\\SANTANU DAS\\OneDrive\\Desktop")

    elif "hello" in command:
        speak("Hello, I am Sonu, your assistant")
    
    elif "search" in command:
        query = command.replace("search", "").strip()
        if query == "":
            speak("What should I search?")
        query = listen()
        speak("Searching " + query)
        os.system(f'start chrome "https://www.google.com/search?q={query}"')
    
    elif "open whatsapp" in command:
        speak("Opening WhatsApp")
        webbrowser.open("https://web.whatsapp.com")
    
    elif "send message" in command:
        message = command.replace("send message", "").strip()
        speak("Sending message")
        time.sleep(5)
        pyautogui.write(message)
        pyautogui.press("enter")

    else:
        speak("Sorry, I did not understand")


def run_voice():
    while True:
        command = listen()

        if command == "":
            continue

        # Wake word check
        if "sonu" in command:

            # Wake word remove
            command = command.replace("sonu", "").strip()

            # Empty command check
            if command == "":
                speak("Yes?")
                continue

            process_command(command)

def send_text():
    command = entry.get().lower()
    entry.delete(0, tk.END)
    chat_box.insert(tk.END, "You: " + command + "\n")
    process_command(command)

# GUI
root = tk.Tk()
root.title("Sonu AI Assistant")
root.geometry("450x600")
root.configure(bg="#1e1e1e")

title = tk.Label(root, text="SONU AI", font=("Arial", 22, "bold"), fg="white", bg="#1e1e1e")
title.pack(pady=10)

chat_box = scrolledtext.ScrolledText(root, height=20, width=50, bg="#2b2b2b", fg="white")
chat_box.pack(pady=10)

entry = tk.Entry(root, width=35)
entry.pack(pady=5)

send_btn = tk.Button(root, text="Send", command=send_text, bg="#2196F3", fg="white")
send_btn.pack(pady=5)

voice_btn = tk.Button(root, text="🎤 Start Listening", command=run_voice, bg="#4CAF50", fg="white")
voice_btn.pack(pady=10)

exit_btn = tk.Button(root, text="❌ Exit", command=root.quit, bg="#f44336", fg="white")
exit_btn.pack(pady=5)

root.mainloop()