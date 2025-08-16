import pyttsx3
from pydub import AudioSegment
from pydub.effects import low_pass_filter, high_pass_filter
import os

def generate_speech(word, voice_id, rate=190, volume=1.0, output_file="temp.wav"):
    """Generate speech for a word and save it as a temporary file."""
    engine = pyttsx3.init()
    engine.setProperty('rate', rate)
    engine.setProperty('volume', volume)
    engine.setProperty('voice', voice_id)
    engine.save_to_file(word, output_file)
    engine.runAndWait()
    return output_file

def apply_bandwidth_effect(audio_file, bandwidth_type):
    """Apply bandwidth effect to the audio file."""
    audio = AudioSegment.from_file(audio_file)
    if bandwidth_type == "narrow":
        audio = high_pass_filter(audio, 500)  # Frequencies below 500 Hz removed
        audio = low_pass_filter(audio, 2000) # Frequencies above 2000 Hz removed
    elif bandwidth_type == "wide":
        audio = audio + 3  # Boost overall volume for richer sound
    return audio

def main():
    """Generate speech with dynamic bandwidth changes."""
    engine = pyttsx3.init()
    voices = engine.getProperty('voices')
    print("\nAvailable Voices:")
    for i, voice in enumerate(voices):
        print(f"{i}: {voice.name} ({'Male' if 'Male' in voice.gender else 'Female'})")
    
    voice_choice = input("Choose a voice by number (default is 0): ").strip()
    voice_id = voices[int(voice_choice) if voice_choice.isdigit() else 0].id
    output_audio = AudioSegment.silent(duration=0)

    print("\nDynamic Bandwidth Speech Generation")
    text = input("Enter your sentence: ")
    words = text.split()

    for i, word in enumerate(words):
        temp_file = f"temp_{i}.wav"
        generate_speech(word, voice_id, output_file=temp_file)
        bandwidth_type = "narrow" if i % 2 == 0 else "wide"
        processed_audio = apply_bandwidth_effect(temp_file, bandwidth_type)
        output_audio += processed_audio
        os.remove(temp_file)

    final_output = "dynamic_bandwidth_speech.wav"
    output_audio.export(final_output, format="wav")
    print(f"Speech saved as {final_output}")

if __name__ == "__main__":
    main()
