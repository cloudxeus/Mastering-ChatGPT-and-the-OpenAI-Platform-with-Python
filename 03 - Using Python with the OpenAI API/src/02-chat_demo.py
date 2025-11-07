from openai import OpenAI
import configparser

cfg = configparser.ConfigParser()
cfg.read("config/config.ini")

client = OpenAI(api_key=cfg.get("openai", "api_key"))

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
            "content":"What are the benefits of using the Azure Web App service?"
        }
    ]
)

print("Response:")
print(response.output_text)



