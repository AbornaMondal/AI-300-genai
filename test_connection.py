import os
from dotenv import load_dotenv
from azure.core.credentials import AzureKeyCredential
from azure.search.documents.indexes import SearchIndexClient

load_dotenv()

endpoint = os.getenv("AZURE_SEARCH_ENDPOINT")
key = os.getenv("AZURE_SEARCH_ADMIN_KEY")

client = SearchIndexClient(
    endpoint=endpoint,
    credential=AzureKeyCredential(key)
)

print("Connected to Azure AI Search!")
print("Available indexes:")

for index in client.list_indexes():
    print(index.name)