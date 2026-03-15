import chromadb

client = chromadb.PersistentClient(path="./chroma_store")

def create_collection(name="resume"):
    collection = client.get_or_create_collection(name=name)
    return collection

def store_embeddings(collection, chunks, embeddings):
    collection.add(
        documents=chunks,
        embeddings=embeddings.tolist(),
        ids=[f"chunk_{i}" for i in range(len(chunks))]
    )

def query_collection(collection, query_embedding, n_results=3):
    results = collection.query(
        query_embeddings=query_embedding.tolist(),
        n_results=n_results
    )
    return results["documents"][0]

if __name__ == "__main__":
    from pdf_parser import extract_text_from_pdf
    from chunker import chunk_text
    from embedder import get_embeddings

    text = extract_text_from_pdf("Referral Resume.pdf")
    chunks = chunk_text(text)
    embeddings = get_embeddings(chunks)

    collection = create_collection()
    store_embeddings(collection, chunks, embeddings)

    query = "leadership experience"
    query_embedding = get_embeddings([query])
    results = query_collection(collection, query_embedding)

    print("Top matching chunks: ")
    for i, result in enumerate(results):
        print(f"\n--- Chunk {i+1} ---")
        print(result)