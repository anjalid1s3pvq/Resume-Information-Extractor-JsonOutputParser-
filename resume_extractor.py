"""
Resume Information Extractor using JsonOutputParser
Extracts structured information from unstructured resume text
"""

import os
from typing import List
from pydantic import BaseModel, Field
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.prompts import PromptTemplate

# Import available providers
try:
    from langchain_groq import ChatGroq
    GROQ_AVAILABLE = True
except ImportError:
    GROQ_AVAILABLE = False

from langchain_openai import ChatOpenAI

def get_default_provider():
    """Detect and return the appropriate provider based on available API keys"""
    groq_key = os.getenv("GROQ_API_KEY", "").strip()
    openai_key = os.getenv("OPENAI_API_KEY", "").strip()
    
    # Check if keys are valid (not placeholders)
    is_valid_openai = openai_key and not openai_key.startswith("sk_your")
    is_valid_groq = groq_key and not groq_key.startswith("gsk_your")
    
    # Prefer the one with a valid API key set
    if is_valid_openai:
        return "openai"
    elif is_valid_groq and GROQ_AVAILABLE:
        return "groq"
    elif GROQ_AVAILABLE:
        return "groq"
    else:
        return "openai"


class ResumeInformation(BaseModel):
    """Structured resume information"""
    name: str = Field(description="Full name of the candidate")
    email: str = Field(description="Email address of the candidate")
    skills: List[str] = Field(description="List of technical or professional skills")
    experience_years: int = Field(description="Total years of professional experience")
    education: List[str] = Field(description="List of educational qualifications")


class ResumeExtractor:
    """
    Extracts structured information from resume text using JsonOutputParser
    """
    
    def __init__(self, model_name: str = None, temperature: float = 0, provider: str = None):
        """
        Initialize the Resume Extractor
        
        Args:
            model_name: The language model to use (auto-selected based on provider if not specified)
            temperature: Temperature for model sampling (0 for deterministic output)
            provider: "groq" or "openai" (auto-detected if not specified)
        """
        # Auto-detect provider if not specified
        if provider is None:
            provider = get_default_provider()
        
        # Set default model name based on provider
        if model_name is None:
            # Use available models
            model_name = "llama-3.3-70b-versatile" if provider == "groq" else "gpt-3.5-turbo"
        
        # Initialize the appropriate LLM
        if provider.lower() == "groq":
            self.llm = ChatGroq(temperature=temperature, model_name=model_name)
        else:
            from langchain_openai import ChatOpenAI
            self.llm = ChatOpenAI(temperature=temperature, model_name=model_name)
        
        self.output_parser = JsonOutputParser(pydantic_object=ResumeInformation)
        self.setup_prompt()
    
    def setup_prompt(self) -> None:
        """Setup the prompt template with format instructions"""
        
        # Get format instructions from the parser
        format_instructions = self.output_parser.get_format_instructions()
        
        # Create the prompt template
        self.prompt = PromptTemplate(
            template="""Extract the resume information from the provided resume text.
            
Resume Text:
{resume_text}

{format_instructions}

Provide the extracted information in the specified JSON format. If any field is not found in the resume, use reasonable defaults (empty string for name/email, empty list for skills/education, 0 for experience_years).""",
            input_variables=["resume_text"],
            partial_variables={"format_instructions": format_instructions},
        )
    
    def extract(self, resume_text: str) -> ResumeInformation:
        """
        Extract structured information from resume text
        
        Args:
            resume_text: Raw resume text
            
        Returns:
            ResumeInformation: Structured resume data
            
        Raises:
            Exception: If parsing fails after retry
        """
        try:
            # Create the processing chain
            chain = self.prompt | self.llm | self.output_parser
            
            # Execute the chain
            result = chain.invoke({"resume_text": resume_text})
            
            # Validate the result
            return ResumeInformation(**result)
        
        except Exception as e:
            print(f"Error parsing resume: {e}")
            # Return empty/default ResumeInformation on error
            return ResumeInformation(
                name="",
                email="",
                skills=[],
                experience_years=0,
                education=[]
            )
    
    def extract_with_error_handling(self, resume_text: str) -> tuple[ResumeInformation, bool]:
        """
        Extract structured information with detailed error handling
        
        Args:
            resume_text: Raw resume text
            
        Returns:
            Tuple of (ResumeInformation, success_bool)
        """
        try:
            chain = self.prompt | self.llm | self.output_parser
            result = chain.invoke({"resume_text": resume_text})
            parsed_data = ResumeInformation(**result)
            return parsed_data, True
        
        except Exception as e:
            print(f"Error during parsing: {str(e)}")
            default_data = ResumeInformation(
                name="",
                email="",
                skills=[],
                experience_years=0,
                education=[]
            )
            return default_data, False
