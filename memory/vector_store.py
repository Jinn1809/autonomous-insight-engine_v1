import chromadb
from chromadb.config import Settings
import uuid

# Initialize Chroma Client
# We use a persistent client so data is saved to disk
client = chromadb.PersistentClient(path="./chroma_db")
collection = client.get_or_create_collection(name="research_reports")

def store_report(query: str, report: str):
    """
    Stores a finalized report in the vector database.
    """
    collection.add(
        documents=[report],
        metadatas=[{"query": query}],
        ids=[str(uuid.uuid4())]
    )
    print(f"Stored report for query: {query}")

def retrieve_similar_reports(query: str, n_results: int = 2):
    """
    Retrieves similar past reports to provide context.
    """
    results = collection.query(
        query_texts=[query],
        n_results=n_results
    )
    
    # Format results
    documents = results["documents"][0]
    if not documents:
        return ""
        
    formatted = "\n\n".join([f"--- Past Report ---\n{doc}" for doc in documents])
    return formatted
