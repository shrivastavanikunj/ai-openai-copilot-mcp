import chromadb
client = chromadb.Client()
collection = client.create_collection("copilot")

def search(embedding, k=5):
    return collection.query(query_embeddings=[embedding], n_results=k)
