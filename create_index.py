
import os
from dotenv import load_dotenv

from azure.core.credentials import AzureKeyCredential
from azure.search.documents.indexes import SearchIndexClient
from azure.search.documents.indexes.models import (
    SearchIndex,
    SearchField,
    SearchFieldDataType,
    SimpleField,
    SearchableField,
    VectorSearch,
    HnswAlgorithmConfiguration,
    VectorSearchProfile
)

load_dotenv()

endpoint = os.getenv("AZURE_SEARCH_ENDPOINT")
key = os.getenv("AZURE_SEARCH_ADMIN_KEY")
index_name = os.getenv("AZURE_SEARCH_INDEX_NAME")

# Connect to Azure AI Search
client = SearchIndexClient(
    endpoint=endpoint,
    credential=AzureKeyCredential(key)
)

# Define index fields
fields = [
    SimpleField(
        name="id",
        type=SearchFieldDataType.String,
        key=True
    ),
    SearchableField(
        name="title",
        type=SearchFieldDataType.String
    ),
    SearchableField(
        name="content",
        type=SearchFieldDataType.String
    ),
    SimpleField(
        name="source",
        type=SearchFieldDataType.String,
        filterable=True
    ),
    SearchField(
        name="content_vector",
        type=SearchFieldDataType.Collection(
            SearchFieldDataType.Single
        ),
        searchable=True,
        vector_search_dimensions=1536,
        vector_search_profile_name="devops-vector-profile"
    )
]

# Configure vector search
vector_search = VectorSearch(
    algorithms=[
        HnswAlgorithmConfiguration(
            name="devops-hnsw"
        )
    ],
    profiles=[
        VectorSearchProfile(
            name="devops-vector-profile",
            algorithm_configuration_name="devops-hnsw"
        )
    ]
)

# Create search index
index = SearchIndex(
    name=index_name,
    fields=fields,
    vector_search=vector_search
)

result = client.create_or_update_index(index)

print("Index created successfully!")
print("Index name:", result.name)
print("Vector dimensions: 1536")
