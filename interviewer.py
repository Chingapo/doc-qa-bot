import anthropic
from vector_store import create_collection, store_embeddings, query_collection
from embedder import get_embeddings
from pdf_parser import extract_text_from_pdf
from chunker import chunk_text

client = anthropic.Client()

def build_prompt(role, context_chunks):
    context = "\n\n".join(context_chunks)
    prompt = f"""You are an expert technical interviewer. You have been given relevant excerpts from a candidate's resume applying for the role of {role}
Based on the resume excerpts below, generate the following:
1. INTERVIEW QUESTIONS (5-7 questions tailored to their actual experience)
2. RED FLAGS (vague claims, gaps, or anything worth probing deeper)
3. SUGGESTED FOLLOW UPS (specific follow up probes based on what they've written)

Resume excerpts:
{context}

Be specific - reference actual details from the resume, not generic questions"""
    return prompt

def generate_interview_brief(pdf_path, role):
    text = extract_text_from_pdf(pdf_path)
    chunks = chunk_text(text)
    embeddings = get_embeddings(chunks)
    
    collection = create_collection()
    store_embeddings(collection, chunks, embeddings)

    query = f"experience skills projects relevant to {role}"
    query_embedding = get_embeddings([query])
    relevant_chunks = query_collection(collection, query_embedding, n_results=5)

    prompt = build_prompt(role, relevant_chunks)

    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens = 1500,
        messages=[{"role": "user", "content": prompt}]
    )

    print(f"Input tokens: {response.usage.input_tokens}")
    print(f"Output tokens: {response.usage.output_tokens}")

    return response.content[0].text

if __name__ == "__main__":
    result = generate_interview_brief("Referral Resume.pdf", "Software Engineer")
    print(result)
