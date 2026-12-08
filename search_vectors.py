
import os
from dotenv import load_dotenv
from openai import OpenAI

from azure.core.credentials import AzureKeyCredential
from azure.search.documents import SearchClient
from azure.search.documents.models import VectorizedQuery

load_dotenv()

# Embedding client
embedding_client = OpenAI(
    base_url=f"{os.getenv('FOUNDRY_ENDPOINT')}/openai/v1/",
    api_key=os.getenv("FOUNDRY_API_KEY")
)

# Search client
search_client = SearchClient(
    endpoint=os.getenv("AZURE_SEARCH_ENDPOINT"),
    index_name=os.getenv("AZURE_SEARCH_INDEX_NAME"),
    credential=AzureKeyCredential(
        os.getenv("AZURE_SEARCH_ADMIN_KEY")
    )
)

# User question
question = "What should I check if my AKS application cannot access Azure Key Vault?"

# Generate question embedding
response = embedding_client.embeddings.create(
    model=os.getenv("EMBEDDING_DEPLOYMENT"),
    input=question
)

query_vector = response.data[0].embedding

# Perform vector search
vector_query = VectorizedQuery(
    vector=query_vector,
    k_nearest_neighbors=3,
    fields="content_vector"
)

results = search_client.search(
    search_text=None,
    vector_queries=[vector_query],
    select=["title", "content", "source"],
    top=3
)

print("\nRelevant search results:\n")

for result in results:
    print("Title:", result["title"])
    print("Source:", result["source"])
    print("Content:", result["content"])
    print("-" * 50)
