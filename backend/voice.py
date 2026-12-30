
import speech_recognition as sr
import subprocess
from main import ask_jarvis


def speak(message):
    subprocess.run(["termux-tts-speak", str(message)])


def listen():
    recognizer = sr.Recognizer()

    print("JARVIS AI VOICE")
    speak("Hello brother. Jarvis is ready.")

    while True:
        try:
            with sr.Microphone() as source:
                print("\nJARVIS is listening...")
                recognizer.adjust_for_ambient_noise(source, duration=0.5)
                audio = recognizer.listen(
                    source, timeout=10, phrase_time_limit=15
                )

            text = recognizer.recognize_google(audio)
            print("You said:", text)

            command = text.lower().strip()

            if any(word in command for word in [
                "exit", "stop", "goodbye", "shutdown"
            ]):
                speak("Goodbye brother. See you soon.")
                break

            print("JARVIS is thinking...")

            answer = ask_jarvis(text)

            print("JARVIS:", answer)
            speak(answer)

        except sr.WaitTimeoutError:
            print("No speech detected.")

        except sr.UnknownValueError:
            print("I couldn't understand that.")

        except sr.RequestError:
            print("Speech service unavailable.")

        except KeyboardInterrupt:
            print("\nJARVIS stopped.")
            break

        except Exception as error:
            print("JARVIS error:", error)
            speak("Brother, something went wrong.")


if __name__ == "__main__":
    listen()

