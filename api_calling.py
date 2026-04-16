from google import genai
from dotenv import load_dotenv
import os
from gtts import gTTS
import io
#loading the encironment variable
load_dotenv()
my_api_key=os.getenv("GEMINI_API_KEY")

#initializing client
client=genai.Client(api_key=my_api_key)

#note generate
def note_generator(images):
    prompt=  """summarize the picture in note format at max 100 words,
       make sure to add necessary markdown to differentiate
        different section"""
    response=client.models.generate_content(
        model="gemini-3-flash-preview",
      
        contents=[images,prompt]
    )
    return response.text
def audio_transcription(text):
   speech=gTTS(text,lang='en',slow=False)
   audio_buffer=io.BytesIO() #ram a jaiga nise.audio bugger a speech ta rakbo
   speech.write_to_fp(audio_buffer)

   return audio_buffer
def quiz_generator(images,difficulty):
    prompt=  f"Generate 3 quizzes bsethe {difficulty}.Make sure to add markdown to differentite the option"
    response=client.models.generate_content(
        model="gemini-3-flash-preview",
      
        contents=[images,prompt]
    )
    return response.text