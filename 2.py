import pyttsx3
import os
from gtts import gTTS

def list_windows_voices(engine):
    """List available voices for Windows (via pyttsx3)."""
    voices = engine.getProperty('voices')
    print("Available Windows Voices:")
    for i, voice in enumerate(voices):
        print(f"{i}: {voice.name} ({voice.gender}) - {voice.languages}")
    return voices

def use_windows_tts():
    """Use pyttsx3 with Windows voices for TTS."""
    engine = pyttsx3.init()
    voices = list_windows_voices(engine)
    
    # Select a voice
    choice = int(input("Choose a voice by number: "))
    if 0 <= choice < len(voices):
        engine.setProperty('voice', voices[choice].id)
    else:
        print("Invalid choice, using default voice.")

    # Adjust rate
    rate = int(input("Enter desired speech rate (default: 200): ") or 200)
    engine.setProperty('rate', rate)

    # Enter text and speak
    text = input("Enter text to speak: ")
    engine.say(text)
    engine.runAndWait()

def use_espeak():
    """Use Espeak for TTS."""
    text = input("Enter text to speak with Espeak: ")
    language = input("Enter language code (default: en): ") or "en"
    os.system(f'espeak -v {language} "{text}"')

def use_gtts():
    """Use gTTS for TTS."""
    text = input("Enter text to convert to speech with gTTS: ")
    language = input("Enter language code (default: en): ") or "en"

    # Convert text to speech and save as an audio file
    tts = gTTS(text=text, lang=language, slow=False)
    filename = "output.mp3"
    tts.save(filename)
    print(f"Audio saved as {filename}")
    os.system(f'start {filename}')  # Use 'open' for macOS or 'xdg-open' for Linux

def main():
    """Main menu to choose TTS engine."""
    print("Select TTS Engine:")
    print("1. Windows Voices (pyttsx3)")
    print("2. Espeak")
    print("3. Google Text-to-Speech (gTTS)")
    print("4. Exit")

    while True:
        choice = input("Enter your choice: ")
        if choice == "1":
            use_windows_tts()
        elif choice == "2":
            use_espeak()
        elif choice == "3":
            use_gtts()
        elif choice == "4":
            print("Exiting program.")
            break
        else:
            print("Invalid choice, please try again.")

if __name__ == "__main__":
    main()
