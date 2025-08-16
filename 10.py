from gtts import gTTS

def text_to_speech(text, output_file):
    tts = gTTS(text=text, lang='en', slow=False)
    tts.save(output_file)

# Example usage
text = input("enter text :-")
output_file = "output10.mp3"
text_to_speech(text, output_file)
print(f"Saved to {output_file}")
