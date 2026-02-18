#!/usr/bin/env python3
"""
Quick demo script showing the interactive Resume Extractor
Run with: python interactive_demo.py
"""

from interactive import InteractiveResumeExtractor
from resume_extractor import ResumeInformation
import json


def demo():
    """Run a quick demo"""
    print("\n" + "="*60)
    print("📄 INTERACTIVE RESUME EXTRACTOR - DEMO")
    print("="*60)
    
    # Initialize app
    app = InteractiveResumeExtractor()
    
    # Demo 1: Load sample resume
    print("\n[DEMO 1] Loading sample resume from file...")
    print("-" * 60)
    
    resume_text = app.load_resume_from_file()
    if resume_text:
        app.extract_and_display(resume_text, "sample_resume.txt")
    
    # Demo 2: Manual input
    print("\n[DEMO 2] Manual resume entry")
    print("-" * 60)
    manual_resume = """
    Jane Doe
    Email: jane.doe@example.com
    
    EXPERIENCE: 10 years in Data Science
    
    SKILLS: Python, Machine Learning, SQL, TensorFlow, Pandas
    
    EDUCATION: MS Data Science, BS Mathematics
    """
    print("Sample resume text provided...")
    app.extract_and_display(manual_resume, "Manual Example")
    
    # Show results
    print("\n[RESULTS] All extracted data:")
    print("-" * 60)
    app.view_results()
    
    # Save results
    print("\n[SAVE] Saving to demo_results.json...")
    app.results_filename = "demo_results.json"
    from pathlib import Path
    # Temporarily override to save with specific name
    data_to_save = []
    for result in app.results:
        data_to_save.append({
            "source": result["source"],
            "resume_preview": result["resume_text"],
            "extracted_data": result["data"],
            "extraction_success": result["success"]
        })
    
    with open("demo_results.json", "w") as f:
        json.dump(data_to_save, f, indent=2)
    
    print("✅ Results saved to demo_results.json")
    
    print("\n✅ Demo complete! Run 'python interactive.py' for full interactive mode.")


if __name__ == "__main__":
    demo()
