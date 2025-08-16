# #########                 #  ##    AFTER    6.PY


import pyttsx3
from textblob import TextBlob

def setup_tts_engine():
    """Initialize and configure the TTS engine."""
    engine = pyttsx3.init('sapi5')
    engine.setProperty('rate', 190)  # Default rate
    engine.setProperty('volume', 1.0)  # Default volume
    return engine

def analyze_sentiment(text):
    """Analyze sentiment of the text using TextBlob."""
    blob = TextBlob(text)
    sentiment_score = blob.sentiment.polarity  # Returns a value between -1 (negative) and 1 (positive)
    return sentiment_score

def adjust_speech_properties(engine, sentiment_score):
    """Adjust speech properties based on sentiment."""
    if sentiment_score > 0.5:
        engine.setProperty('rate', 200)  # Fast rate for positive sentiment
        engine.setProperty('volume', 1.0)  # Max volume
    elif sentiment_score < -0.5:
        engine.setProperty('rate', 130)  # Slow rate for negative sentiment
        engine.setProperty('volume', 0.7)  # Softer volume
    else:
        engine.setProperty('rate', 170)  # Neutral rate
        engine.setProperty('volume', 1.0)  # Default volume

def speak_with_dynamic_properties(engine, text):
    """Speak text with dynamic properties based on sentiment."""
    sentiment_score = analyze_sentiment(text)
    adjust_speech_properties(engine, sentiment_score)
    
    engine.say(text)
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
