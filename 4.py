import pyttsx3

def setup_tts_engine():
    """Initialize and configure the TTS engine with custom properties."""
    engine = pyttsx3.init('sapi5')

    # Set custom audio properties
    engine.setProperty('chunk', 256)  # Chunk size
    engine.setProperty('bandwidth', 2)  # Bandwidth property (example: 2 kHz)
    engine.setProperty('channels', 1)  # Mono audio (1 channel)
    engine.setProperty('sampleRate', 44100)  # Standard CD-quality sample rate
    engine.setProperty('rate', 190)  # Speed of speech
    engine.setProperty('volume', 1.0)  # Maximum volume

    # Get available voices
    voices = engine.getProperty('voices')
    print("\nAvailable Voices:")
    for i, voice in enumerate(voices):
        print(f"{i}: {voice.name} ({voice.gender}) - {voice.languages}")

    # Default to female voice if no user input
    default_voice_index = 1
    engine.setProperty('voice', voices[default_voice_index].id)  # Default to female voice

    # Allow user to choose a voice
    try:
        voice_choice = int(input(f"\nChoose a voice by number (default is {default_voice_index}): "))
        if 0 <= voice_choice < len(voices):
            engine.setProperty('voice', voices[voice_choice].id)
        else:
            print(f"Invalid choice, using default voice: {voices[default_voice_index].name}")
    except ValueError:
        print(f"No input provided. Using default voice: {voices[default_voice_index].name}")

    return engine

def save_speech_to_file(engine, text):
    """Save the speech as an audio file in a user-specified format."""
    formats = {
        1: 'mp3',
        2: 'wav'
    }
    print("\nAvailable Formats:")
    for key, value in formats.items():
        print(f"{key}: {value}")

    # Ask user to choose a format
    try:
        format_choice = int(input("Choose the format by number: "))
        file_format = formats.get(format_choice, 'mp3')
    except ValueError:
        print("Invalid input. Defaulting to MP3 format.")
        file_format = 'mp3'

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
    """Convert text to speech using the current engine settings."""
    try:
        engine.say(text)
        engine.runAndWait()
    except Exception as e:
        print(f"Error during TTS: {e}")

def main():
    """Main program to convert text to speech with user interaction."""
    print("Welcome to the Advanced Text-to-Speech Program with Custom Settings!")
    engine = setup_tts_engine()

    while True:
        text = input("\nEnter text to convert to speech (or type 'exit' to quit): ")
        if text.lower() == 'exit':
            print("Exiting program. Goodbye!")
            break

        # Convert text to speech
        text_to_speech(engine, text)

        # Ask if the user wants to save the file
        save_choice = input("Do you want to save this speech as a file? (yes/no): ").strip().lower()
        if save_choice in ['yes', 'y']:
            save_speech_to_file(engine, text)

if __name__ == "__main__":
    main()
