import tkinter as tk
from tkinter import messagebox
import threading
import pyttsx3
import speech_recognition as sr
import os
import webbrowser
import pyautogui
import time
import wikipedia
import urllib.parse  # For proper URL encoding

# Initialize the text-to-speech engine
engine = pyttsx3.init()


def set_funny_accent():
    voices = engine.getProperty('voices')
    for voice in voices:
        if "english" in voice.name.lower() and "male" in voice.name.lower():
            engine.setProperty('voice', voice.id)
            break
    engine.setProperty('rate', 160)
    engine.setProperty('volume', 1.0)

set_funny_accent()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def listen():
    speak("Hi I am April I'm all yours... What would you like me to do?")
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        while True:
            try:
                audio = recognizer.listen(source, timeout=10)
                command = recognizer.recognize_google(audio).lower()
                execute_command(command)
            except sr.UnknownValueError:
                speak("Oops! I didn't catch that. Could you please repeat?")
            except sr.RequestError:
                speak("Oh no! It seems my internet connection is playing hide-and-seek.")

def execute_command(command):
    if "youtube" in command:
        speak("Opening YouTube. Don't spend too much time watching cat videos!")
        webbrowser.open("https://www.youtube.com")
    elif "music" in command:
        speak("Playing a music for you on YouTube.")
        webbrowser.open("https://www.youtube.com/watch?v=k0Ka-deab1s")
    elif "play" in command:
        speak("Playing gayatri mantra for you on YouTube.")
        webbrowser.open("https://www.youtube.com/watch?v=lRQ4VTcAljU")
    elif "linkedin" in command:
        speak("Opening LinkedIn. Time to network like a pro!")
        webbrowser.open("https://www.linkedin.com/feed/")
    elif "notepad" in command:
        open_notepad_and_type()
    elif "wikipedia" in command:
       
        search_query = command.split("wikipedia", 1)[-1].strip()
        if search_query:
            search_wikipedia(search_query)
        else:
            speak("What would you like me to search on Wikipedia?")
    elif "dhoni" in command:
        speak("I don't like to talk about credit stealers. He is the biggest credit stealer in cricketing history. The match fixer The Tuk Tuk academy When he will retire I will celebrate")
    elif "quit" in command or "exit" in command:
        stop_assistant()
    else:
    
        search_google(command)

def open_notepad_and_type():
    speak("Opening Notepad. Let's get typing!")
    os.system("notepad")
    time.sleep(2)
    pyautogui.typewrite("Hi I am April")
    pyautogui.press("enter")
    pyautogui.typewrite("Feel free to ask me for anything else. I'm here to help!")

def search_wikipedia(query):
    try:
        speak(f"Searching Wikipedia for {query}. Hang tight!")
        result = wikipedia.summary(query, sentences=2)
        speak("Here’s what I found: " + result)
        messagebox.showinfo("Wikipedia Result", result)
    except wikipedia.exceptions.DisambiguationError as e:
        speak(f"Multiple results found. Can you be more specific? Options include: {', '.join(e.options[:3])}")
    except wikipedia.exceptions.PageError:
        speak("Hmm, Wikipedia seems stumped on this one!")
    except Exception as e:
        speak("Oops! Something went wrong with the Wikipedia search.")

def search_google(query):
    if query:
        encoded_query = urllib.parse.quote_plus(query)
        speak(f"Googling {query}. Searching faster than light!")
        webbrowser.open(f"https://www.google.com/search?q={encoded_query}")
    else:
        speak("What should I Google for you? Don't keep me guessing!")

def stop_assistant():
    speak("Goodbye! It was a pleasure assisting you. Have a fantastic day!")
    root.destroy()

def start_assistant():
    threading.Thread(target=listen).start()


root = tk.Tk()
root.title("AI Voice Assistant")
root.geometry("500x400")


try:
    bg_image = tk.PhotoImage(file="AI.png")
    bg_label = tk.Label(root, image=bg_image)
    bg_label.place(relwidth=1, relheight=1)
except Exception as e:
    print(f"Error loading background image: {e}")

label = tk.Label(root, text="Welcome to Your Funny AI Assistant!", font=("Helvetica", 18), bg="lightblue", pady=10)
label.pack(pady=20)

listen_button = tk.Button(root, text="Start Listening", font=("Helvetica", 14), bg="green", fg="white", command=start_assistant)
listen_button.pack(pady=10)

exit_button = tk.Button(root, text="Exit", font=("Helvetica", 14), bg="red", fg="white", command=stop_assistant)
exit_button.pack(pady=10)

root.mainloop()              