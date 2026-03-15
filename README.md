# RAG Interview Assistant

An AI-powered interview preparation tool that helps interviewers conduct sharper, more informed interviews.

Upload a candidate's resume and specify the role — the assistant analyzes the resume using semantic search and generates:

- **Tailored interview questions** grounded in the candidate's actual experience
- **Red flags** — vague claims, inflated titles, or unsubstantiated skills worth probing
- **Suggested follow-ups** to pressure-test specific resume claims

Built to surface the difference between candidates who look good on paper and those who can actually deliver.

## Tech Stack
- Python
- Anthropic Claude API (claude-sonnet-4-6)
- sentence-transformers (all-MiniLM-L6-v2)
- ChromaDB (vector store)
- pypdf

## Usage
```bash
python main.py <path_to_resume.pdf> "<role>"
python main.py resume.pdf "Software Engineer"
```

## Setup
```bash
python -m venv .venv
.venv\Scripts\activate
pip install anthropic pypdf sentence-transformers chromadb
```

Set your Anthropic API key as an environment variable:
```
ANTHROPIC_API_KEY=sk-ant-...
```