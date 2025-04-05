from gtts import gTTS
from playsound import playsound

language = 'en'
mytext = 'Hello, how are you? I am a text to speech model.'
speech = gTTS(text=mytext, lang=language, slow=False)

speech.save("output.mp3")

# Play the saved audio
playsound("output.mp3")
