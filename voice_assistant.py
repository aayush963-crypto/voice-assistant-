# assistant.py - Beginner Voice Assistant
import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import sys

# Initialize
listener = sr.Recognizer()
tts = pyttsx3.init()
tts.setProperty('rate', 160)

def speak(text):
    print("Assistant:", text)
    tts.say(text)
    tts.runAndWait()

def listen():
    with sr.Microphone() as source:
        print("Listening...")
        listener.adjust_for_ambient_noise(source, duration=0.5)
        audio = listener.listen(source, phrase_time_limit=6)
    try:
        command = listener.recognize_google(audio)
        command = command.lower()
        print("You:", command)
    except sr.UnknownValueError:
        return ""
    except sr.RequestError:
        speak("Speech recognition service is unavailable.")
        return ""
    return command

def tell_time():
    now = datetime.datetime.now().strftime("%I:%M %p")
    speak(f"The time is {now}")

def tell_date():
    today = datetime.date.today().strftime("%B %d, %Y")
    speak(f"Today's date is {today}")

def handle_command(command):
    if not command:
        return
    if 'hello' in command or 'hi' in command:
        speak("Hello! How can I help you?")
    elif 'time' in command:
        tell_time()
    elif 'date' in command:
        tell_date()
    elif 'open youtube' in command:
        speak("Opening YouTube.")
        webbrowser.open("https://www.youtube.com")
    elif 'search for' in command:
        query = command.split('search for',1)[1].strip()
        if query:
            speak(f"Searching the web for {query}")
            webbrowser.open(f"https://www.google.com/search?q={query}")
        else:
            speak("What should I search for?")
    elif 'exit' in command or 'stop' in command or 'quit' in command:
        speak("Goodbye!")
        sys.exit(0)
    else:
        speak("Sorry, I didn't understand that. Try 'time', 'date', 'search for...' or 'open YouTube'.")

def main():
    speak("Simple assistant started. Say a command.")
    while True:
        cmd = listen()
        handle_command(cmd)

if __name__ == "__main__":
    main()
