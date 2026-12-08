
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

endpoint = os.getenv("FOUNDRY_ENDPOINT")
api_key = os.getenv("FOUNDRY_API_KEY")
deployment = os.getenv("EMBEDDING_DEPLOYMENT")

client = OpenAI(
    base_url=f"{endpoint}/openai/v1/",
    api_key=api_key
)

text = "Azure Kubernetes Service is a managed Kubernetes service."

response = client.embeddings.create(
    model=deployment,
    input=text
)

embedding = response.data[0].embedding

print("Embedding generated successfully!")
print("Vector dimensions:", len(embedding))
print("First 5 values:", embedding[:5])
