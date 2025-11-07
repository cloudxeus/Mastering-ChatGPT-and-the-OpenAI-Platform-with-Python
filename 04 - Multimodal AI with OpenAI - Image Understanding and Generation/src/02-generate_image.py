from openai import OpenAI
import configparser
import base64

cfg = configparser.ConfigParser()
cfg.read("config/config.ini")

client = OpenAI(api_key=cfg.get("openai", "api_key"))

prompt = """
Design a professional logo for CloudXeus Technology Services FZE.
The design should be inspired by a cloud-style emblem, conveying strength, reliability, and innovation — similar in shape and layout to famous logos, but completely unique.
Use cool blue and silver hues
Include stylized typography for 'CloudXeus' as the main focus, with 'Technology Services FZE' in smaller, modern lettering.
The logo should look clean, tech-forward, and bold, suitable for a cloud and AI solutions company.
"""

result = client.images.generate(
    model="gpt-image-1",
    prompt=prompt,
    n=1,
    size="1024x1024",
    quality="low" #low,medium,high
)

# Retrieve the Base64 data
image_base64 = result.data[0].b64_json
image_bytes = base64.b64decode(image_base64)


with open("cloudxeus_logo.png", "wb") as f:
    f.write(image_bytes)

print("Saved image as cloudxeus_logo.png")