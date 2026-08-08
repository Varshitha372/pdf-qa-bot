import chromadb


# Create persistent ChromaDB client
client = chromadb.PersistentClient(path="chroma_db")

# Create or get collection
collection = client.get_or_create_collection(
    name="pdf_documents"
)


def clear_vector_store():
    """
    Remove all previously stored PDF chunks.
    This makes the vector store contain only the latest uploaded PDF.
    """

    existing = collection.get()

    if existing["ids"]:
        collection.delete(ids=existing["ids"])

    print("Previous vector store data cleared.")


def store_embeddings(chunks, embeddings):
    """
    Store chunks and their embeddings in ChromaDB.
    """

    ids = [f"chunk_{i}" for i in range(len(chunks))]

    collection.add(
        ids=ids,
        documents=chunks,
        embeddings=embeddings
    )

    print(f"Stored {len(chunks)} chunks in ChromaDB")


def search_similar_chunks(query_embedding, top_k=3):
    """
    Search for the most relevant chunks.
    """

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k
    )

    return results["documents"][0]