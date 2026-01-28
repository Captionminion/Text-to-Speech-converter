'''
#install gtts for converting text into human voice
from gtts import gTTS
import pyttsx3
#rom playsound import playsound
import os# allows python to talk to your operating system to play audio file

# ask user for text
text=input("Enter text you want to hear:")
#askuser for language
language=input("Enter language(en=english, hi=Hindi, fr=French):")
#convert text to speech
tts=gTTS(text=text,lang=language)
#save audio file
tts.save("audio/voice.mp3")
#play ausdio using pyttsx3
engine=pyttsx3.init()
engine.say(text)
engine.runAndWait()
'''
from gtts import gTTS
import os

text=input("Enter text you want to hear:")

#generate MP3
tts=gTTS(text=text)
file_path=os.path.join("audio","voice.mp3")
tts.save(file_path)

#play the MP3 using default media player
os.startfile(file_path)




