from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController
import threading
import pyttsx3
import speech_recognition as sr
import cv2
import os
import webbrowser
import pyautogui
import time
import wikipedia
import urllib.parse

# Initialize text-to-speech
engine = pyttsx3.init()

class SpiralSphere(Entity):
    def __init__(self):
        super().__init__(
            model='sphere',
            texture='perlin_noise',
            scale=1.5,
            double_sided=True,
            color=color.cyan
        )
        self.spiral_rotation = Vec3(0, 0, 0)
        self.particles = []
        self.create_spiral_particles()

    def create_spiral_particles(self):
        for i in range(100):
            particle = Entity(
                model='sphere',
                scale=0.1,
                color=color.random_color(),
                position=(0, 0, 0)
            )
            self.particles.append(particle)

    def update(self):
        self.rotation += self.spiral_rotation * time.dt
        self.spiral_rotation.y += 0.1
        
        # Animate particles in spiral pattern
        for i, p in enumerate(self.particles):
            angle = i * 0.1 + time.time()
            p.position = (
                math.cos(angle) * 2,
                math.sin(angle * 2) * 2,
                math.sin(angle) * 2
            )
            p.rotation_y += 2

class AIAssistant(Entity):
    def __init__(self):
        super().__init__()
        self.sphere = SpiralSphere()
        self.setup_ui()
        self.listening = False

    def setup_ui(self):
        # Main panel
        self.panel = Entity(
            model='quad',
            scale=(0.6, 0.8),
            color=color.dark_gray,
            position=(0.6, 0),
            parent=camera.ui
        )

        # Title text
        Text("April AI", position=(-0.3, 0.4), scale=2, parent=self.panel)

        # Modern buttons
        self.start_btn = Button(
            text='Start Assistant',
            color=color.azure,
            highlight_color=color.cyan,
            position=(-0.3, 0.2),
            scale=(0.6, 0.1),
            parent=self.panel,
            on_click=self.start_verification
        )

        self.search_btn = Button(
            text='Search',
            color=color.orange,
            highlight_color=color.yellow,
            position=(-0.3, 0.05),
            scale=(0.6, 0.1),
            parent=self.panel,
            on_click=self.start_search
        )

        self.exit_btn = Button(
            text='Exit',
            color=color.red,
            highlight_color=color.pink,
            position=(-0.3, -0.1),
            scale=(0.6, 0.1),
            parent=self.panel,
            on_click=self.stop_assistant
        )

        # Search field
        self.search_field = InputField(
            position=(-0.3, 0.3),
            scale=(0.6, 0.08),
            parent=self.panel,
            active=False
        )

        # Status text
        self.status_text = Text(
            text="Ready",
            position=(-0.3, -0.25),
            color=color.green,
            parent=self.panel
        )

    def start_verification(self):
        self.status_text.text = "Verifying identity..."
        threading.Thread(target=self.verify_identity).start()

    def verify_identity(self):
        if self.face_check():
            self.start_listening()
        else:
            self.password_check()

    def face_check(self):
        try:
            face_cascade = cv2.CascadeClassifier(
                cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
            )
            cap = cv2.VideoCapture(0)
            ret, frame = cap.read()
            cap.release()
            
            if ret:
                gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
                faces = face_cascade.detectMultiScale(gray, 1.3, 5)
                return len(faces) > 0
            return False
        except:
            return False

    def password_check(self):
        recognizer = sr.Recognizer()
        with sr.Microphone() as source:
            try:
                audio = recognizer.listen(source, timeout=5)
                return "april" in recognizer.recognize_google(audio).lower()
            except:
                return False

    def start_listening(self):
        self.status_text.text = "Listening..."
        self.listening = True
        threading.Thread(target=self.voice_processing).start()

    def voice_processing(self):
        recognizer = sr.Recognizer()
        with sr.Microphone() as source:
            while self.listening:
                try:
                    audio = recognizer.listen(source, timeout=5)
                    command = recognizer.recognize_google(audio).lower()
                    self.process_command(command)
                except sr.UnknownValueError:
                    self.status_text.text = "Couldn't understand"
                except:
                    pass

    def process_command(self, command):
        self.status_text.text = f"Processing: {command[:20]}..."
        # Keep your existing command processing logic
        if "youtube" in command:
            webbrowser.open("https://youtube.com")
        elif "music" in command:
            webbrowser.open("https://www.youtube.com/watch?v=k0Ka-deab1s")
        elif "play" in command:
            webbrowser.open("https://www.youtube.com/watch?v=lRQ4VTcAljU")
        elif "wikipedia" in command:
            self.wikipedia_search(command.split("wikipedia")[-1].strip())
        elif "exit" in command or "quit" in command:
            self.stop_assistant()
        else:
            self.execute_search(command)

    def wikipedia_search(self, query):
        try:
            result = wikipedia.summary(query, sentences=2)
            self.show_popup("Wikipedia Result", result)
        except:
            self.show_popup("Error", "Search failed!")

    def execute_search(self, query=None):
        query = query or self.search_field.text
        if query:
            webbrowser.open(f"https://google.com/search?q={urllib.parse.quote(query)}")
            self.search_field.text = ''

    def show_popup(self, title, content):
        WindowPanel(
            title=title,
            content=content,
            position=(0, 0.2),
            parent=camera.ui
        )

    def stop_assistant(self):
        self.listening = False
        application.quit()

# Voice configuration
def configure_voice():
    engine.setProperty('rate', 160)
    engine.setProperty('volume', 1.0)
    voices = engine.getProperty('voices')
    for voice in voices:
        if "english" in voice.name.lower() and "male" in voice.name.lower():
            engine.setProperty('voice', voice.id)
            break
configure_voice()

# Initialize and run application
app = Ursina()
window.title = "April AI - Quantum Interface"
window.fullscreen = False
window.borderless = False
window.color = color.black

assistant = AIAssistant()
camera.position = (0, 0, -6)

def input(key):
    if key == 'escape':
        assistant.stop_assistant()
    if key == 'space':
        assistant.start_listening()

app.run()