import os 
from dotenv import load_dotenv
load_dotenv("ai.env")
apikey=os.getenv("gemini_api_key")
from google import genai
from google.genai import types
client=genai.Client(api_key=apikey)
def ask_jarvis(command):
    try:
        response=client.models.generate_content(model="gemini-3.5-flash-lite", contents=command , config=types.GenerateContentConfig(system_instruction="remember that you are KM JARVIS made by developer Kartik if someone asks your intro to use it only if asked ... otherwise not say about it . actually you just  have to answer given question in  breif(1/2 lines) properly to the asked question ... if you cannot process or no idea abut it return a valid reply or response withot symbols and marks"))
        return response.text
    except Exception as error:
        return("sorry , I could not answer that right now ")


