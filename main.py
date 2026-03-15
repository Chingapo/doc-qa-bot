import os
os.environ["TOKENIZERS_PARALLELISM"] = "false"
os.environ["HF_HUB_DISABLE_IMPLICIT_TOKEN"] = "1"

import sys
from interviewer import generate_interview_brief

def main():
    if len(sys.argv) != 3:
        print("Usage: python main.py <path_to_resume.pdf> <role>")
        print("Example: python main.py Referral Resume.pdf Software Engineer")
        sys.exit(1)
    
    pdf_path = sys.argv[1]
    role = sys.argv[2]

    if not os.path.exists(pdf_path):
        print(f"Error: File {pdf_path} not found.")
        sys.exit(1)

    if not pdf_path.endswith(".pdf"):
        print(f"Error: FIle {pdf_path} is not a PDF")
        sys.exit(1)
    

    print(f"Analyzing resume for role {role}...")
    print("Please wait...")

    try: 
        result = generate_interview_brief(pdf_path, role)
        print(result)
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()