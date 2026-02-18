"""
Example usage of the Resume Information Extractor
"""

import json
import os
from dotenv import load_dotenv
from resume_extractor import ResumeExtractor


# Load environment variables
load_dotenv()

# Sample resume text
SAMPLE_RESUME = """
John Smith
Email: john.smith@example.com
Phone: (555) 123-4567

PROFESSIONAL SUMMARY
Skilled software engineer with 8 years of experience in full-stack development.
Passionate about building scalable applications and mentoring junior developers.

TECHNICAL SKILLS
- Programming Languages: Python, JavaScript, Java, SQL
- Frameworks: Django, React, Spring Boot
- Databases: PostgreSQL, MongoDB, Redis
- Tools: Git, Docker, Kubernetes, Jenkins
- Cloud Platforms: AWS, Azure

PROFESSIONAL EXPERIENCE

Senior Software Engineer | Tech Company Inc. | Jan 2020 - Present
- Led development of microservices architecture serving 1M+ users
- Mentored 5 junior developers
- Improved system performance by 40%

Software Engineer | StartUp Corp | Jun 2018 - Dec 2019
- Built REST APIs using Flask and Django
- Implemented automated testing pipeline
- Reduced deployment time by 50%

Junior Developer | Web Solutions Ltd. | Jul 2016 - May 2018
- Developed front-end features using React
- Fixed bugs and improved code quality
- Participated in code reviews

EDUCATION
Bachelor of Science in Computer Science | University of Technology | 2016
Certification in Cloud Architecture | AWS Academy | 2021
"""


def main():
    """Main function to demonstrate resume extraction"""
    
    # Check if API key is set
    if not os.getenv("GROQ_API_KEY") and not os.getenv("OPENAI_API_KEY"):
        print("Error: GROQ_API_KEY or OPENAI_API_KEY environment variable not set")
        print("Please set your API key to run this example")
        return
    
    # Initialize extractor (auto-detects provider based on available API keys)
    print("Initializing Resume Extractor...\n")
    extractor = ResumeExtractor()
    
    # Extract information
    print("Extracting resume information...\n")
    extracted_data = extractor.extract(SAMPLE_RESUME)
    
    # Display results
    print("=" * 50)
    print("EXTRACTED RESUME INFORMATION")
    print("=" * 50)
    print(json.dumps(extracted_data.model_dump(), indent=2))
    print("=" * 50)
    
    # Show individual fields
    print("\nParsed Information:")
    print(f"Name: {extracted_data.name}")
    print(f"Email: {extracted_data.email}")
    print(f"Years of Experience: {extracted_data.experience_years}")
    print(f"Skills: {', '.join(extracted_data.skills)}")
    print(f"Education: {', '.join(extracted_data.education)}")
    
    # Demonstrate error handling
    print("\n" + "=" * 50)
    print("TESTING ERROR HANDLING")
    print("=" * 50)
    
    short_resume = "This is a very short resume with minimal information."
    data, success = extractor.extract_with_error_handling(short_resume)
    
    print(f"Parsing successful: {success}")
    print(json.dumps(data.model_dump(), indent=2))


if __name__ == "__main__":
    main()
