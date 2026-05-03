import speech_recognition as sr
import pyttsx3
import webbrowser
from datetime import datetime
import requests

engine = pyttsx3.init()
listener = sr.Recognizer()

def talk(text):
    engine.say(text)
    engine.runAndWait()

talk("Your voice assistant is now active. Please say something.")

while True:
    try:
        with sr.Microphone() as mic:
            print("Listening...")
            audio = listener.listen(mic)
            command = listener.recognize_google(audio, language="en-IN")
            command = command.lower()
            print("You said:", command)

        # Speak → Type on screen
        print("Typed:", command)

        # Open websites
        if "open youtube" in command:
            talk("Opening YouTube")
            webbrowser.open("https://www.youtube.com")

        elif "open google" in command:
            talk("Opening Google")
            webbrowser.open("https://www.google.com")

        elif "open facebook" in command:
            talk("Opening Facebook")
            webbrowser.open("https://www.facebook.com")

        elif "open instagram" in command:
            talk("Opening Instagram")
            webbrowser.open("https://www.instagram.com")

        elif "open" in command:
            site = command.replace("open ", "")
            talk(f"Opening {site}")
            webbrowser.open(f"https://www.{site}.com")

        # Time
        elif "time" in command:
            current_time = datetime.now().strftime("%I:%M %p")
            talk(f"The time is {current_time}")
            print("Time:", current_time)

        # Weather
        elif "weather" in command:
            city = "Lucknow"
            url = f"https://wttr.in/{city}?format=%C+%t"
            weather = requests.get(url).text
            talk(f"The weather in {city} is {weather}")
            print("Weather:", weather)

        # Search meaning on Google
        else:
            talk("Searching on Google")
            webbrowser.open("https://www.google.com/search?q=" + command)

    except Exception:
        talk("Sorry, I did not understand. Please say again.")
