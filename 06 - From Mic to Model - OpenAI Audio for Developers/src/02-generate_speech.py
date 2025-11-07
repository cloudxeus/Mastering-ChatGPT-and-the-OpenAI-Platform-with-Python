from openai import OpenAI
import configparser

cfg = configparser.ConfigParser()
cfg.read("config/config.ini")

client = OpenAI(api_key=cfg.get("openai", "api_key"))

text = """
Hi and a warm welcome to this fast track course for students who are preparing for the AZ-104 exam.
I have five videos as part of this fast track series, and we’ll begin with Azure Compute.
"""

with client.audio.speech.with_streaming_response.create(
    model="gpt-4o-mini-tts",
    voice="nova",      
    input=text   
) as response:
    response.stream_to_file("az104_intro.wav")

print("Audio generated and saved to az104_intro.wav")