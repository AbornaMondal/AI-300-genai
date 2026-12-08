# Azure AI Search & RAG -- DevOps Knowledge Assistant

A hands-on AI-300 learning project that builds a Retrieval-Augmented
Generation (RAG) application over Azure and DevOps text documents.

The project uses **Azure AI Search Basic** for indexing and retrieval,
**Azure AI Foundry `text-embedding-3-small`** for embeddings, and
**GPT-4.1-mini** for grounded answer generation. The chat model is
hosted in a separate Foundry resource/project from the embedding model.

## Project objectives

-   Create and connect to an Azure AI Search index.
-   Ingest documents, split text into chunks, generate embeddings, and
    upload vectors.
-   Compare keyword, vector, and hybrid search.
-   Build an end-to-end RAG question-answering pipeline.
-   Practise grounding responses in retrieved source content.

## Architecture

``` text
Local TXT documents
       |
       v
Python ingestion script
       |
       +--> Paragraph chunking
       |
       +--> Foundry text-embedding-3-small
       |         |
       |         v
       |    1536-dimensional vectors
       |
       v
Azure AI Search Basic
  devops-knowledge-index
       |
       v
User question --> Question embedding --> Vector retrieval
                                      |
                                      v
                         Retrieved chunks + question
                                      |
                                      v
                                  GPT-4.1-mini
                                      |
                                      v
                         Grounded answer + sources
```

## Azure resources and configuration

  Component              Configuration
  ---------------------- -----------------------------------------------------
  Azure AI Search        Basic tier, one replica, one partition
  Search index           `devops-knowledge-index`
  Embedding model        `text-embedding-3-small`
  Embedding dimensions   1536
  Chat model             GPT-4.1-mini
  Chat model location    Separate Foundry resource/project
  Runtime                Python in WSL Ubuntu
  SDKs                   `azure-search-documents`, `openai`, `python-dotenv`

## Project structure

``` text
ai-300-genai/
├── documents/
│   ├── aks.txt
│   ├── azure-vm.txt
│   └── terraform.txt
├── .venv/
├── .env                  # Secrets; do not commit
├── .gitignore
├── create_index.py
├── test_connection.py
├── test_embeddings.py
├── ingest.py
├── search_vectors.py
├── search_vectors_3.py
└── rag.py
```

Your local search-script filenames may differ depending on how you saved
the exercises.

## Prerequisites

-   Azure subscription.
-   Azure AI Search Basic service.
-   Foundry embedding deployment (`text-embedding-3-small`).
-   GPT-4.1-mini chat deployment accessible through an OpenAI-compatible
    API.
-   Python 3 and a virtual environment.
-   Network access to the Azure services.

## Setup

### 1. Create and activate a virtual environment

``` bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2. Install dependencies

``` bash
pip install openai python-dotenv azure-search-documents
```

### 3. Configure `.env`

Create a `.env` file in the project root:

``` env
# Azure AI Search
AZURE_SEARCH_ENDPOINT=https://<your-search-service>.search.windows.net
AZURE_SEARCH_ADMIN_KEY=<your-search-admin-key>
AZURE_SEARCH_INDEX_NAME=devops-knowledge-index

# Embedding deployment
FOUNDRY_ENDPOINT=https://<your-embedding-resource-endpoint>
FOUNDRY_API_KEY=<your-embedding-api-key>
EMBEDDING_DEPLOYMENT=text-embedding-3-small

# Chat deployment in a separate Foundry resource/project
CHAT_FOUNDRY_ENDPOINT=<your-chat-resource-endpoint>
CHAT_FOUNDRY_API_KEY=<your-chat-api-key>
CHAT_DEPLOYMENT=<your-gpt-4.1-mini-deployment-name>
```

Use the exact deployment name and the endpoint format supported by the
deployed model's OpenAI-compatible API. A model catalogue name and
deployment name are not necessarily identical.

**Security:** Never commit `.env` or share API keys. Keep placeholder
values in `.env.example` if you want to document the required variables.

### 4. Create the search index

``` bash
python create_index.py
```

The index schema contains:

  Field              Purpose
  ------------------ -----------------------------------
  `id`               Unique key for each chunk
  `title`            Document title
  `content`          Text chunk
  `source`           Original filename
  `content_vector`   1536-dimensional embedding vector

The vector field uses an HNSW algorithm configuration and a vector
search profile.

### 5. Verify the Search connection

``` bash
python test_connection.py
```

Expected output includes:

``` text
Connected to Azure AI Search!
Available indexes:
devops-knowledge-index
```

### 6. Verify embedding generation

``` bash
python test_embeddings.py
```

The script should report successful embedding generation and a vector
dimension count of **1536**.

### 7. Ingest documents

Place the three `.txt` files in `documents/`, then run:

``` bash
python ingest.py
```

The ingestion script: 1. Resolves the documents directory relative to
the Python script. 2. Reads each `.txt` file. 3. Splits text into
non-empty paragraphs. 4. Generates an embedding for each chunk. 5.
Uploads each chunk, its metadata, and its vector to Azure AI Search.

Successful run during the learning session:

  Source file         Chunks uploaded
  ----------------- -----------------
  `aks.txt`                         5
  `azure-vm.txt`                    6
  `terraform.txt`                   6
  **Total**                    **17**

### 8. Compare search approaches

``` bash
python search_vectors_3.py
```

The comparison script executes:

-   **Keyword search:** lexical matching using Azure AI Search text
    search.
-   **Vector search:** nearest-neighbour retrieval using the question
    embedding.
-   **Hybrid search:** keyword and vector retrieval combined using
    Reciprocal Rank Fusion (RRF).

The test query `AKS Key Vault workload identity` returned relevant AKS
chunks. Hybrid search combined the two ranking lists; its RRF scores are
not directly comparable to BM25 or vector similarity scores.

### 9. Run the RAG application

``` bash
python rag.py
```

Enter a question when prompted. The application:

1.  Generates an embedding for the question.
2.  Retrieves the top three vector-search results.
3.  Builds a prompt from the retrieved context and question.
4.  Calls GPT-4.1-mini.
5.  Prints the answer and source filenames.

Example:

``` text
What should I check if AKS cannot access Key Vault?
```

The tested answer identified: - Workload identity configuration. - The
Key Vault Secrets User role. - Network connectivity and private DNS
resolution for the Key Vault private endpoint.

An out-of-scope test question,
`How do I configure an Azure Load Balancer?`, produced the fallback
response that the documents did not contain the answer.

## Current implementation and limitations

This is a learning/demo implementation, not a production-ready RAG
service.

-   Chunking currently splits on paragraphs; token-based chunking and
    overlap are not implemented yet.
-   The RAG script currently uses vector retrieval with
    `k_nearest_neighbors=3`.
-   The prompt instructs the model to answer only from retrieved
    context.
-   The application prints source filenames but does not yet provide
    detailed chunk-level citations.
-   There is no relevance-score threshold yet. Low-relevance chunks may
    still be passed to the model and listed as sources.
-   Hybrid search is currently a separate comparison exercise; the RAG
    application has not yet been switched to hybrid retrieval.
-   Semantic ranking, metadata filtering, retrieval evaluation, and
    Prompt flow are future exercises.
-   The sample knowledge base contains only three small text files.

## Learning progress

### Completed

-   [x] Create Azure AI Search Basic service.
-   [x] Connect using the Python SDK.
-   [x] Create a vector-enabled search index.
-   [x] Connect to `text-embedding-3-small`.
-   [x] Generate 1536-dimensional embeddings.
-   [x] Read and paragraph-chunk local documents.
-   [x] Upload chunks and vectors to Azure AI Search.
-   [x] Implement keyword search.
-   [x] Implement vector search.
-   [x] Implement hybrid search and inspect RRF scores.
-   [x] Build an end-to-end vector-based RAG question-answering script.
-   [x] Test a relevant question and an out-of-scope question.

### Planned next

-   [ ] Configure semantic ranking and compare hybrid results with and
    without reranking.
-   [ ] Add metadata filtering.
-   [ ] Explore search tuning and vector search parameters.
-   [ ] Implement token-based chunking and overlap.
-   [ ] Improve prompt engineering and grounding.
-   [ ] Add detailed source citations.
-   [ ] Add retrieval relevance thresholds and fallback handling.
-   [ ] Evaluate retrieval relevance, groundedness, and answer quality.
-   [ ] Optimise the RAG pipeline.
-   [ ] Practise orchestration and evaluation with Prompt flow.

## Troubleshooting

### `No documents found!`

Resolve the documents directory relative to the script, not the
terminal's current directory:

``` python
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DOCUMENT_FOLDER = BASE_DIR / "documents"

print("Document directory:", DOCUMENT_FOLDER)
print("Folder exists:", DOCUMENT_FOLDER.exists())
print("Files found:", list(DOCUMENT_FOLDER.glob("*.txt")))
```

### Azure AI Search connection errors

Verify the Search endpoint, admin key, index name, and active Python
environment. Confirm `azure-search-documents` is installed in that
environment.

### Embedding errors

Verify that the embedding endpoint and key belong to the embedding
deployment, that the deployment name is correct and available, and that
the vector dimension matches the index field (1536 in this project).

### Chat model `404 Resource not found`

Verify that: - The chat endpoint belongs to the GPT-4.1-mini
resource/deployment. - The endpoint format matches the API being
called. - `CHAT_DEPLOYMENT` is the exact deployment name. - The
deployment is available.

The embedding and chat models can be hosted in separate Foundry
resources. This project uses separate clients and credentials for them.

## Security

-   Do not commit `.env`, API keys, or Search admin keys.
-   Keep `.venv/` out of version control.
-   Prefer Microsoft Entra ID authentication and least-privilege access
    for production-oriented implementations.
-   Rotate credentials if they are accidentally exposed.

## Cost management

-   Azure AI Search Basic is billed while the service exists, including
    idle time.
-   Keep one replica and one partition for this small exercise unless a
    test requires otherwise.
-   Embedding and chat model requests incur usage charges.
-   Avoid provisioning VMs or managed compute for scripts that can run
    locally.
-   Check Azure Cost Management after practice sessions.
-   Delete billable resources when finished if they are not needed for
    the next session. Recreating the Search service may require
    recreating the index and re-ingesting documents.

------------------------------------------------------------------------

Built as a practical learning project for **AI-300 preparation**.
