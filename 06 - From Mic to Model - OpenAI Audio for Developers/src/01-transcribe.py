from openai import OpenAI
import configparser

cfg = configparser.ConfigParser()
cfg.read("config/config.ini")
audio_path = "audio/recording01.mp3"

client = OpenAI(api_key=cfg.get("openai", "api_key"))

transcript = client.audio.transcriptions.create(
    model="whisper-1",
    file=open(audio_path, "rb")
)
print(transcript.text)