
import os
from dotenv import load_dotenv
from openai import OpenAI

from azure.core.credentials import AzureKeyCredential
from azure.search.documents import SearchClient
from azure.search.documents.models import VectorizedQuery

load_dotenv()

# 1. Embedding client
embedding_client = OpenAI(
    base_url=f"{os.getenv('FOUNDRY_ENDPOINT')}/openai/v1/",
    api_key=os.getenv("FOUNDRY_API_KEY")
)

# 2. Chat client (different Foundry project)
chat_client = OpenAI(
    base_url=f"{os.getenv('CHAT_FOUNDRY_ENDPOINT')}",
    api_key=os.getenv("CHAT_FOUNDRY_API_KEY")
)

# 3. Azure AI Search client
search_client = SearchClient(
    endpoint=os.getenv("AZURE_SEARCH_ENDPOINT"),
    index_name=os.getenv("AZURE_SEARCH_INDEX_NAME"),
    credential=AzureKeyCredential(
        os.getenv("AZURE_SEARCH_ADMIN_KEY")
    )
)


def ask_question(question):

    # Step 1: Generate question embedding
    embedding_response = embedding_client.embeddings.create(
        model=os.getenv("EMBEDDING_DEPLOYMENT"),
        input=question
    )

    query_vector = embedding_response.data[0].embedding

    # Step 2: Retrieve relevant chunks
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

    retrieved_chunks = list(results)

    if not retrieved_chunks:
        print("No relevant documents found.")
        return

    # Step 3: Build context
    context = ""

    for i, result in enumerate(retrieved_chunks, start=1):
        context += (
            f"\nSource {i}: {result['source']}\n"
            f"Content: {result['content']}\n"
        )

    # Step 4: Create grounded prompt
    prompt = f"""
    Answer the question using only the provided context.

    If the answer is not available in the context,
    say that the documents do not contain the answer.

    Context:
    {context}

    Question:
    {question}
    """

    # Step 5: Generate answer
    # response = chat_client.responses.create(
    #     model=os.getenv("CHAT_DEPLOYMENT"),
    #     messages=[
    #         {
    #             "role": "system",
    #             "content": "You are an Azure Cloud and DevOps assistant."
    #         },
    #         {
    #             "role": "user",
    #             "content": prompt
    #         }
    #     ],
    #     temperature=0
    # )
    # print("\nAI ANSWER:\n")
    # print(response.choices[0].message.content)
    
    response = chat_client.responses.create(
        model=os.getenv("CHAT_DEPLOYMENT"),
        instructions="You are an Azure Cloud and DevOps assistant. Answer only using the provided context.",
        input=prompt,
        temperature=0
    )

    print("\nAI ANSWER:\n")
    print(response.output_text)
        
    print("\nSOURCES:")

    for result in retrieved_chunks:
        print("-", result["source"])


if __name__ == "__main__":
    question = input("Ask your DevOps question: ")
    ask_question(question)
