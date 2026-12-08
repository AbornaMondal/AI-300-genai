
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("CHAT_FOUNDRY_API_KEY"),
    base_url="https://dona-ai-500.services.ai.azure.com/openai/v1/"
)

response = client.responses.create(
    model=os.getenv("CHAT_DEPLOYMENT"),
    input="Hello! Explain what Azure AI Foundry is in simple terms."
)

print(response.output_text)
