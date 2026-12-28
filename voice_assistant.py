"""A simple voice assistant that listens for a few phrases and speaks its replies."""
from datetime import datetime

import pyttsx3
import speech_recognition as sr


def get_reply(command):
    """Return the reply and whether the conversation should end."""
    command = command.lower()
    if "bye" in command:
        return "Goodbye! Have a great day.", True
    if "how are you" in command:
        return "I'm doing well, thank you!", False
    if "time" in command:
        return f"It is {datetime.now():%I:%M %p}.", False
    if "hello" in command:
        return "Hello there!", False
    return "Sorry, I didn't understand that. Can you please repeat it?", False


def speak(text):
    print("Assistant:", text)
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()


def listen(recognizer):
    with sr.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        print("Say something:")
        audio = recognizer.listen(source)

    try:
        command = recognizer.recognize_google(audio)
    except sr.UnknownValueError:
        print("Sorry, could not understand the audio.")
        return None
    except sr.RequestError as error:
        print(f"Speech recognition is unavailable: {error}")
        return None
    print("You:", command)
    return command


def main():
    recognizer = sr.Recognizer()
    speak("Hello! I am your voice assistant. How can I help you today?")
    finished = False
    while not finished:
        command = listen(recognizer)
        if command:
            reply, finished = get_reply(command)
            speak(reply)


if __name__ == "__main__":
    main()
