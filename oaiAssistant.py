import speech_recognition as sr
import pyttsx3
import webbrowser
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

# Create OpenAI client
client = OpenAI()

# Initialize text-to-speech engine once
engine = pyttsx3.init()


def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()


def listen():
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print("Listening...")

        # Reduce background-noise problems
        recognizer.adjust_for_ambient_noise(source, duration=0.5)

        try:
            audio = recognizer.listen(
                source,
                timeout=5,
                phrase_time_limit=10
            )
        except sr.WaitTimeoutError:
            print("No speech detected.")
            return ""

    try:
        command = recognizer.recognize_google(audio)
        print("You said:", command)
        return command.lower()

    except sr.UnknownValueError:
        print("Sorry, I couldn't understand the audio.")
        return ""

    except sr.RequestError as e:
        print("Speech recognition error:", e)
        return ""


def generate_response(prompt):
    try:
        response = client.responses.create(
            model="gpt-5-mini",
            instructions=(
                "You are a helpful voice assistant. "
                "Give short and clear responses because they will be spoken aloud."
            ),
            input=prompt
        )

        return response.output_text

    except Exception as e:
        print("OpenAI API error:", e)
        return "Sorry, I could not generate a response."


def main():
    speak("Hi Amaan! How can I assist you?")

    while True:
        command = listen()

        # If nothing was recognized, listen again
        if not command:
            continue

        if "exit" in command or "quit" in command or "goodbye" in command:
            speak("Goodbye Amaan!")
            break

        elif "open youtube" in command:
            speak("Opening YouTube.")
            webbrowser.open("https://www.youtube.com")

        elif "open google" in command:
            speak("Opening Google.")
            webbrowser.open("https://www.google.com")

        else:
            response = generate_response(command)
            speak(response)


if __name__ == "__main__":
    main()