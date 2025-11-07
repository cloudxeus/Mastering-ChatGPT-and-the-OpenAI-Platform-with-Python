from openai import OpenAI
import configparser

cfg = configparser.ConfigParser()
cfg.read("config/config.ini")

client = OpenAI(api_key=cfg.get("openai", "api_key"))
response = client.responses.create(
    model="gpt-5",
    inputs="What are the benefits of using Python with the OpenAI API?"
)

print(response.output_text)