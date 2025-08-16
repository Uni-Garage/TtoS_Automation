import pyttsx3

def setup_tts_engine():
    """Initialize and configure the TTS engine."""
    engine = pyttsx3.init()

    # Get available voices and print them for user selection
    voices = engine.getProperty('voices')
    print("\nAvailable Voices:")
    for i, voice in enumerate(voices):
        print(f"{i}: {voice.name} ({voice.gender}) - {voice.languages}")

    # User chooses a voice
    voice_choice = int(input("Choose a voice by number: "))
    if 0 <= voice_choice < len(voices):
        engine.setProperty('voice', voices[voice_choice].id)
    else:
        print("Invalid choice, using default voice.")

    # Set rate of speech
    default_rate = engine.getProperty('rate')
    print(f"\nDefault Speech Rate: {default_rate}")
    new_rate = input("Enter desired speech rate (default is recommended): ")
    if new_rate.isdigit():
        engine.setProperty('rate', int(new_rate))
    else:
        print("Invalid input, using default rate.")

    return engine

def save_speech_to_file(engine, text):
    """Save the speech as an audio file in a user-specified format."""
    formats = {
        1: 'mp3',
        2: 'wav',
        3: 'ogg',
    }
    print("\nAvailable Formats:")
    for key, value in formats.items():
        print(f"{key}: {value}")

    # Ask user to choose a format
    format_choice = int(input("Choose the format by number: "))
    file_format = formats.get(format_choice, 'mp3')

    # Ask user for a filename
    filename = input(f"Enter the filename (without extension): ").strip()
    if not filename:
        print("Invalid filename. Using 'output'.")
        filename = "output"

    # Append the format to the filename
    output_file = f"{filename}.{file_format}"

    # Save the speech to file
    try:
        engine.save_to_file(text, output_file)
        engine.runAndWait()
        print(f"Speech saved successfully as {output_file}")
    except Exception as e:
        print(f"Error saving file: {e}")

def text_to_speech(engine, text):
    """Convert text to speech with current engine settings."""
    try:
        engine.say(text)
        engine.runAndWait()
    except Exception as e:
        print(f"Error during TTS: {e}")

def main():
    """Main program for text-to-speech with user preferences."""
    print("Welcome to the Advanced Text-to-Speech Program!")
    engine = setup_tts_engine()

    while True:
        text = input("\nEnter text to convert to speech (or type 'exit' to quit): ")
        if text.lower() == 'exit':
            print("Exiting program. Goodbye!")
            break

        # Convert to speech
        text_to_speech(engine, text)

        # Ask if the user wants to save the file
        save_choice = input("Do you want to save this speech as a file? (yes/no): ").strip().lower()
        if save_choice in ['yes', 'y']:
            save_speech_to_file(engine, text)

if __name__ == "__main__":
    main()
