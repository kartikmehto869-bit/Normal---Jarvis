from google import genai
from google.genai import types
import os 
from dotenv import load_dotenv
load_dotenv("ai.env")
apikey=os.getenv("gemini_api_key")
client=genai.Client(api_key=apikey)
def text_correction(command):
    try:
        response=client.models.generate_content(model="gemini-3.5-flash-lite", contents=command , config=types.GenerateContentConfig(system_instruction="you are a helpful voice assistant  , you have to return corrected input that will be send to jarvis  . give autocoreected text of input without any symbols or markdown so its easy to speak aloud assuming this will be given to jarvis and try not to change anything untill its necessary and logical . if 1 or 2 words like greeting  , hey , javis,hey jarvis,hello... are inputs just autocorrect and return correct  text of input"))
        return response.text
    except Exception as error:
        return("sorry , I couldnot process that right now ")


