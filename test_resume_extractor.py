"""
Unit tests for the Resume Information Extractor
"""

import unittest
import json
import os
from dotenv import load_dotenv
from resume_extractor import ResumeInformation, ResumeExtractor


load_dotenv()


class TestResumeInformation(unittest.TestCase):
    """Test the ResumeInformation Pydantic model"""
    
    def test_valid_resume_information(self):
        """Test creating valid resume information"""
        resume = ResumeInformation(
            name="John Doe",
            email="john@example.com",
            skills=["Python", "JavaScript"],
            experience_years=5,
            education=["BS Computer Science"]
        )
        self.assertEqual(resume.name, "John Doe")
        self.assertEqual(resume.email, "john@example.com")
        self.assertEqual(len(resume.skills), 2)
        self.assertEqual(resume.experience_years, 5)
    
    def test_empty_resume_information(self):
        """Test creating empty resume information"""
        resume = ResumeInformation(
            name="",
            email="",
            skills=[],
            experience_years=0,
            education=[]
        )
        self.assertEqual(resume.name, "")
        self.assertEqual(len(resume.skills), 0)
    
    def test_resume_to_json(self):
        """Test converting resume to JSON"""
        resume = ResumeInformation(
            name="Jane Smith",
            email="jane@example.com",
            skills=["Java", "SQL"],
            experience_years=3,
            education=["MS Software Engineering"]
        )
        json_data = json.dumps(resume.model_dump())
        self.assertIn("Jane Smith", json_data)
        self.assertIn("jane@example.com", json_data)


class TestResumeExtractor(unittest.TestCase):
    """Test the ResumeExtractor class"""
    
    @classmethod
    def setUpClass(cls):
        """Set up test fixtures"""
        has_openai_key = os.getenv("OPENAI_API_KEY") and os.getenv("OPENAI_API_KEY") != "sk_your_valid_openai_key"
        has_groq_key = os.getenv("GROQ_API_KEY") and os.getenv("GROQ_API_KEY") != "gsk_your_groq_key_here"
        
        if not has_openai_key and not has_groq_key:
            cls.skip_llm_tests = True
        else:
            cls.skip_llm_tests = False
            # Use the appropriate provider
            if has_openai_key:
                cls.extractor = ResumeExtractor(provider="openai")
            else:
                cls.extractor = ResumeExtractor(provider="groq")
    
    def test_extractor_initialization(self):
        """Test extractor initialization"""
        if self.skip_llm_tests:
            self.skipTest("OpenAI or Groq API key not available")
        
        self.assertIsNotNone(self.extractor.llm)
        self.assertIsNotNone(self.extractor.output_parser)
        self.assertIsNotNone(self.extractor.prompt)
    
    def test_prompt_has_format_instructions(self):
        """Test that prompt contains format instructions"""
        if self.skip_llm_tests:
            self.skipTest("OpenAI or Groq API key not available")
        
        prompt_str = str(self.extractor.prompt)
        self.assertTrue(
            "format_instructions" in prompt_str or "JSON" in str(self.extractor.prompt.template)
        )
    
    def test_extraction_returns_resume_information(self):
        """Test that extraction returns ResumeInformation object"""
        if self.skip_llm_tests:
            self.skipTest("OpenAI or Groq API key not available")
        
        sample_resume = "John Doe, john@example.com, 5 years experience, Python developer"
        result = self.extractor.extract(sample_resume)
        
        self.assertIsInstance(result, ResumeInformation)
    
    def test_error_handling_returns_default(self):
        """Test that error handling returns default ResumeInformation"""
        if self.skip_llm_tests:
            self.skipTest("OpenAI or Groq API key not available")
        
        result, success = self.extractor.extract_with_error_handling("")
        
        self.assertIsInstance(result, ResumeInformation)
        # Can be True or False depending on whether extraction succeeds


class TestJsonOutputFormat(unittest.TestCase):
    """Test JSON output format"""
    
    def test_resume_json_structure(self):
        """Test that resume information produces correct JSON structure"""
        resume = ResumeInformation(
            name="Test User",
            email="test@example.com",
            skills=["Skill1", "Skill2"],
            experience_years=5,
            education=["Degree1"]
        )
        
        json_data = resume.model_dump()
        
        # Verify all required fields are present
        self.assertIn("name", json_data)
        self.assertIn("email", json_data)
        self.assertIn("skills", json_data)
        self.assertIn("experience_years", json_data)
        self.assertIn("education", json_data)
        
        # Verify correct types
        self.assertIsInstance(json_data["name"], str)
        self.assertIsInstance(json_data["email"], str)
        self.assertIsInstance(json_data["skills"], list)
        self.assertIsInstance(json_data["experience_years"], int)
        self.assertIsInstance(json_data["education"], list)


if __name__ == "__main__":
    unittest.main()
