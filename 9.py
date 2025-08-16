import pyttsx3
from joblib import load
from sklearn.preprocessing import LabelEncoder
import pandas as pd

# Load the trained model
model_filename = 'speech_emotion_model.h5'
model = load(model_filename)

# Recreate the encoder (ensure the same encoding as during training)
encoder = LabelEncoder()
emotions = ['Angry', 'Happy', 'Sad', 'Love', 'Comedy']
encoder.fit(emotions)

# Initialize the TTS engine
engine = pyttsx3.init('sapi5')

# Adjust TTS properties based on predicted attributes
def adjust_speech_properties(emotion, engine):
    emotion_encoded = encoder.transform([emotion])[0]
    predicted_properties = model.predict([[emotion_encoded]])[0]
    rate, pitch, volume = predicted_properties
    
    # Apply the properties to the TTS engine
    engine.setProperty('rate', int(rate))
    engine.setProperty('volume', float(volume))
    
    # Set pitch via a workaround since pyttsx3 doesn't support it directly
    if pitch > 0.5:
        voice_id = 0  # High-pitched voice (select based on available voices)
    else:
        voice_id = 1  # Low-pitched voice
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[voice_id].id)

# Process and speak the sentence
def process_sentence(sentence, emotion, engine):
    print(f"Reading sentence with emotion '{emotion}': {sentence}")
    adjust_speech_properties(emotion, engine)
    engine.say(sentence)  # Speak the entire sentence in one go
    engine.runAndWait()

# Example usage
if __name__ == "__main__":
    while True:
        # Get user input
        sentence = input("Enter a sentence to read (or type 'exit' to quit): ")
        if sentence.lower() == 'exit':
            print("Exiting program.")
            break
        emotion = input(f"Enter an emotion for the sentence ({', '.join(emotions)}): ").capitalize()
        
        # Validate emotion
        if emotion not in emotions:
            print(f"Invalid emotion. Choose from: {', '.join(emotions)}")
            continue
        
        # Read the sentence with the specified emotion
        process_sentence(sentence, emotion, engine)
