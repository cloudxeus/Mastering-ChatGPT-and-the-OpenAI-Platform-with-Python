from openai import OpenAI
import configparser,base64

cfg = configparser.ConfigParser()
cfg.read("config/config.ini")

client = OpenAI(api_key=cfg.get("openai", "api_key"))

image_path = "images/img1.png"
with open(image_path, "rb") as f:
    b64 = base64.b64encode(f.read()).decode("utf-8")
data_url = f"data:image/png;base64,{b64}"

response = client.responses.create(
    model="gpt-5",
    instructions="""You are an expert Azure Exam Coach and Microsoft Certified Trainer (MCT) specializing in the AZ-104: Microsoft Azure Administrator certification.
Your learner is preparing for the exam and wants to understand concepts deeply, build hands-on experience and get prepared to pass the exam""",
    input=[
        {
            "role": "developer",
            "content":"Answer with: 1) a concise definition (1–2 sentences), "
                "2) 2–3 bullet points focused on AZ-104 relevance, "
                "3) one short real-world Azure example. "
                "Keep total under ~120 words."
        },
        {
            "role": "user",
            "content":[
                {"type": "input_text", "text": "Explain the concept illustrated in this image."},
                 {"type": "input_image", "image_url": data_url}
            ]
        }
    ]
)

print("Response:")
print(response.output_text)
print("Input Tokens :", response.usage.input_tokens)
print("Output Tokens:", response.usage.output_tokens)
print("Total Tokens :", response.usage.total_tokens)
print("Reasoning tokens:", response.usage.output_tokens_details.reasoning_tokens)


