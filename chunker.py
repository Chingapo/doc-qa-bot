def chunk_text(text, chunk_size=500, overlap=50):
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end]
        chunks.append(chunk)
        start = end - overlap
    return chunks

if __name__ == "__main__":
    from pdf_parser import extract_text_from_pdf
    text = extract_text_from_pdf("Referral Resume.pdf")
    chunks = chunk_text(text)
    print(f"Total Chunks: {len(chunks)}")
    print(f"First Chunk: {chunks[0]}")
    print(f"Second Chunk: {chunks[1]}")