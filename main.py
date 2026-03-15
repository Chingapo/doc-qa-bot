import sys
from interviewer import generate_interview_brief

def main():
    if len(sys.argv) != 3:
        print("Usage: python main.py <path_to_resume.pdf> <role>")
        print("Example: python main.py Referral Resume.pdf Software Engineer")
        sys.exit(1)
    
    pdf_path = sys.argv[1]
    role = sys.argv[2]

    print(f"Analyzing resume for role {role}...")
    print("Please wait...")

    result = generate_interview_brief(pdf_path, role)
    print(result)

if __name__ == "__main__":
    main()