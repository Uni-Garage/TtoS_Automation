##########     ADJUSTING THE BAND WIDTHS FOR EACH WORD   ###############


import pyttsx3

def setup_tts_engine():
    """Initialize and configure the TTS engine."""
    engine = pyttsx3.init('sapi5')
    engine.setProperty('rate', 190)  # Default rate
    engine.setProperty('volume', 1.0)  # Default volume
    return engine

def speak_with_dynamic_properties(engine, text):
    """Speak text with dynamic property adjustments based on the word content."""
    words = text.split()
    for word in words:
        # Dynamically adjust properties based on specific conditions
        if word.lower() in ['exciting', 'important', 'amazing']:
            engine.setProperty('rate', 200)  # Faster rate for emphasis
            engine.setProperty('volume', 1.0)  # Maximum volume
        elif word.lower() in ['calm', 'relaxed', 'peaceful']:
            engine.setProperty('rate', 150)  # Slower rate for soothing words
            engine.setProperty('volume', 0.8)  # Softer volume
        else:
            engine.setProperty('rate', 190)  # Default rate
            engine.setProperty('volume', 1.0)  # Default volume

        # Speak each word
        engine.say(word)

    engine.runAndWait()

def main():
    """Main program to demonstrate dynamic speech properties."""
    engine = setup_tts_engine()

    print("Welcome to the Dynamic Speech Program!")
    while True:
        text = input("\nEnter text to convert to speech (or type 'exit' to quit): ")
        if text.lower() == 'exit':
            print("Exiting program. Goodbye!")
            break

        # Speak the text with dynamic properties
        speak_with_dynamic_properties(engine, text)

if __name__ == "__main__":
    main()
