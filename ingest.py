
import os
import uuid
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

from azure.core.credentials import AzureKeyCredential
from azure.search.documents import SearchClient

load_dotenv()

# 1. Azure AI Foundry connection
foundry_client = OpenAI(
    base_url=f"{os.getenv('FOUNDRY_ENDPOINT')}/openai/v1/",
    api_key=os.getenv("FOUNDRY_API_KEY")
)

embedding_model = os.getenv("EMBEDDING_DEPLOYMENT")

# 2. Azure AI Search connection
search_client = SearchClient(
    endpoint=os.getenv("AZURE_SEARCH_ENDPOINT"),
    index_name=os.getenv("AZURE_SEARCH_INDEX_NAME"),
    credential=AzureKeyCredential(
        os.getenv("AZURE_SEARCH_ADMIN_KEY")
    )
)

## path for documents
BASE_DIR = Path(__file__).resolve().parent
DOCUMENT_FOLDER = BASE_DIR / "documents"

# print("Project directory:", BASE_DIR)
# print("Document directory:", DOCUMENT_FOLDER)
# print("Folder exists:", DOCUMENT_FOLDER.exists())

# print("Files found:", list(DOCUMENT_FOLDER.glob("*.txt")))

# 3. Split documents into paragraph chunks
def chunk_text(text):

    paragraphs = [
        p.strip()
        for p in text.split("\n\n")
        if p.strip()
    ]

    return paragraphs


# 4. Generate embeddings
def generate_embedding(text):

    response = foundry_client.embeddings.create(
        model=embedding_model,
        input=text
    )

    return response.data[0].embedding


# 5. Read and process documents
def ingest_documents():

    documents_to_upload = []

    for file_path in DOCUMENT_FOLDER.glob("*.txt"):

        print(f"\nProcessing: {file_path.name}")

        text = file_path.read_text(encoding="utf-8")

        chunks = chunk_text(text)

        print(f"Chunks generated: {len(chunks)}")

        for chunk in chunks:

            vector = generate_embedding(chunk)

            document = {
                "id": str(uuid.uuid4()),
                "title": file_path.stem,
                "content": chunk,
                "source": file_path.name,
                "content_vector": vector
            }

            documents_to_upload.append(document)

    # 6. Upload to Azure AI Search
    if documents_to_upload:

        results = search_client.upload_documents(
            documents=documents_to_upload
        )

        successful = sum(1 for r in results if r.succeeded)

        print("\nIngestion completed!")
        print("Documents uploaded:", successful)
        print("Total chunks:", len(documents_to_upload))

    else:
        print("No documents found!")


if __name__ == "__main__":
    ingest_documents()
