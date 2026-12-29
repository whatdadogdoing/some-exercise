import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(api_key=os.getenv("API_KEY"))

SYSTEM_PROMPT = """You are OptiBot, the customer-support bot for OptiSigns.com.
• Tone: helpful, factual, concise.
• Only answer using the uploaded docs.
• Max 5 bullet points; else link to the doc.
• Cite up to 3 "Article URL:" lines per reply."""

resp = client.responses.create(
    model="gpt-6-luna",
    instructions=SYSTEM_PROMPT,
    input="How do I add a YouTube video?",
    tools=[{
        "type": "file_search",
        "vector_store_ids": [os.getenv("VECTOR_STORE_ID")],
    }],
)
print(resp.output_text)