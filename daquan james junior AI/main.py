import speech_recognition as sr
import webbrowser
import pyttsx3
import requests
from music_library import music

recognizer = sr.Recognizer()

def speak(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()

newsapi = "50353c915feb4ad38558a30e8fa0fb38"

def processCommand(c):
    c = c.lower()
    if "open google" in c:
        speak("Opening Google")
        webbrowser.open("https://www.google.com")

    elif "open youtube" in c:
        speak("Opening YouTube")
        webbrowser.open("https://www.youtube.com")

    elif c.startswith("play"):
        parts = c.split(" ", 1)
        if len(parts) > 1:
            song = parts[1]
            link = music.get(song)
            if link:
                speak(f"Playing {song}")
                webbrowser.open(link)
            else:
                speak("Song not found in library.")
        else:
            speak("Please specify a song name.")

    elif "news" in c:
        r = requests.get(f"https://newsapi.org/v2/top-headlines?country=in&apiKey={newsapi}")
        data = r.json()
        if data.get("status") == "ok" and data.get("totalResults", 0) > 0:
            for i, article in enumerate(data["articles"][:5], start=1):
                speak(f"{i}. {article['title']}")
        else:
            speak("No articles found or API limit reached.")

    else:
        speak("I didn’t understand that command.")

if __name__ == "__main__":
    speak("Jarvis initializing")
    while True:
        try:
            with sr.Microphone() as source:
                print("Listening...")
                audio = recognizer.listen(source, phrase_time_limit=3)
                word = recognizer.recognize_google(audio)

            if word.lower() == "jarvis":
                speak("ya")
                with sr.Microphone() as source:
                    print("Command listening...")
                    audio = recognizer.listen(source)
                    command = recognizer.recognize_google(audio)
                processCommand(command)

        except Exception as e:
            print("Error:", e)
