import pyttsx3

def setup_tts_engine():
    """Initialize and configure the TTS engine."""
    engine = pyttsx3.init()

    # Get available voices
    voices = engine.getProperty('voices')

    # Filter male and female voices based on voice name (approximation)
    male_voices = [voice for voice in voices if any(keyword in voice.name.lower() for keyword in ['male', 'man', 'david', 'john'])]
    female_voices = [voice for voice in voices if any(keyword in voice.name.lower() for keyword in ['female', 'woman', 'susan', 'anna'])]

    # Display available voices
    print("\nAvailable Voices:")
    for i, voice in enumerate(voices):
        print(f"{i}: {voice.name} - {voice.languages}")

    # Prompt user for gender selection
    gender_choice = input("\nSelect gender for the voice (male/female): ").strip().lower()
    if gender_choice == 'male' and male_voices:
        selected_voices = male_voices
    elif gender_choice == 'female' and female_voices:
        selected_voices = female_voices
    else:
        print("Invalid choice or no voices available for the selected gender. Using all available voices.")
        selected_voices = voices

    # Allow user to select specific voice
    print("\nFiltered Voices:")
    for i, voice in enumerate(selected_voices):
        print(f"{i}: {voice.name} - {voice.languages}")

    voice_choice = input("\nChoose a voice by number (or press Enter to use default): ")
    if voice_choice.isdigit() and 0 <= int(voice_choice) < len(selected_voices):
        engine.setProperty('voice', selected_voices[int(voice_choice)].id)
    else:
        print("Invalid choice or no input, using default voice.")

    # Set speech rate
    default_rate = engine.getProperty('rate')
    print(f"\nDefault Speech Rate: {default_rate}")
    new_rate = input("Enter desired speech rate (leave blank for default): ")
    if new_rate.isdigit():
        engine.setProperty('rate', int(new_rate))
    else:
        print("Invalid input or no input provided, using default rate.")

    return engine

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

        text_to_speech(engine, text)

if __name__ == "__main__":
    main()
