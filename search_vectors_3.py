##comparing 3 approaches :keyword search, vector search and hybrid search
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

question = "AKS Key Vault workload identity"

# Generate query embedding
response = embedding_client.embeddings.create(
    model=os.getenv("EMBEDDING_DEPLOYMENT"),
    input=question
)

query_vector = response.data[0].embedding

# Vector query
vector_query = VectorizedQuery(
    vector=query_vector,
    k_nearest_neighbors=3,
    fields="content_vector"
)


def display_results(title, results):

    print(f"\n{'=' * 55}")
    print(title)
    print('=' * 55)

    for result in results:

        print("\nTitle:", result["title"])
        print("Source:", result["source"])
        print("Score:", result["@search.score"])
        print("Content:", result["content"])


# 1. Keyword search
keyword_results = list(
    search_client.search(
        search_text=question,
        select=["title", "content", "source"],
        top=3
    )
)

display_results("KEYWORD SEARCH", keyword_results)


# 2. Vector search
vector_results = list(
    search_client.search(
        search_text=None,
        vector_queries=[vector_query],
        select=["title", "content", "source"],
        top=3
    )
)

display_results("VECTOR SEARCH", vector_results)


# 3. Hybrid search
hybrid_results = list(
    search_client.search(
        search_text=question,
        vector_queries=[vector_query],
        select=["title", "content", "source"],
        top=3
    )
)

display_results("HYBRID SEARCH", hybrid_results)
