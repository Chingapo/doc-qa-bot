import os

os.environ["TOKENIZERS PARALLELISM"] = "false"
os.environ["HF_HUB_DISABLE_IMPLICIT_TOKEN"] = "1"

from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

def get_embeddings(chunks):
    embeddings = model.encode(chunks)
    return embeddings

if __name__ == "__main__":
    from pdf_parser import extract_text_from_pdf
    from chunker import chunk_text

    text = extract_text_from_pdf("Referral Resume.pdf")
    chunks = chunk_text(text)
    embeddings = get_embeddings(chunks)
    print(f"Number of Embeddings: {len(embeddings)}")
    print(f"Embedding dimensions: {len(embeddings[0])}")