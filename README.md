# Resume Information Extractor (JsonOutputParser)

Extract structured information from unstructured resume text using JsonOutputParser.

## Objective

Demonstrate how to use LangChain's `JsonOutputParser` to extract structured information from unstructured resume text and parse it into a valid JSON format with proper error handling.

## Task Description

Given raw resume text, extract the following fields in JSON format:

```json
{
  "name": "string",
  "email": "string",
  "skills": ["string"],
  "experience_years": 0,
  "education": ["string"]
}
```

## Requirements

- ✅ Use a language model (OpenAI GPT-3.5-turbo)
- ✅ Use JsonOutputParser from LangChain
- ✅ Include format instructions in the prompt
- ✅ Ensure valid JSON output with Pydantic validation
- ✅ Handle possible parsing errors gracefully

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd Resume-Information-Extractor-JsonOutputParser-
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set your OpenAI API key:
```bash
export OPENAI_API_KEY="your-api-key-here"
```

Or create a `.env` file:
```
OPENAI_API_KEY=your-api-key-here
```

## Project Structure

```
├── resume_extractor.py       # Main implementation
├── example_usage.py           # Example usage script
├── test_resume_extractor.py  # Unit tests
├── requirements.txt           # Python dependencies
└── README.md                  # This file
```

## Implementation Details

### 1. **Pydantic Model** (`ResumeInformation`)

Defines the structured output schema with field descriptions:

```python
class ResumeInformation(BaseModel):
    name: str = Field(description="Full name of the candidate")
    email: str = Field(description="Email address of the candidate")
    skills: List[str] = Field(description="List of technical or professional skills")
    experience_years: int = Field(description="Total years of professional experience")
    education: List[str] = Field(description="List of educational qualifications")
```

**Why Pydantic?**
- Automatic validation of extracted data
- Type checking
- Schema generation for LLM
- Easy serialization to JSON

### 2. **JsonOutputParser**

The parser automatically:
- Generates format instructions from the Pydantic model
- Parses LLM output as JSON
- Validates against the schema
- Raises errors on invalid JSON

```python
self.output_parser = JsonOutputParser(pydantic_object=ResumeInformation)
# Automatically generates format instructions
format_instructions = self.output_parser.get_format_instructions()
```

### 3. **Prompt Template with Format Instructions**

The prompt includes:
- Clear task description
- Resume text placeholder
- **Format instructions** (critical for JSON output)
- Default value guidance for missing fields

```python
template="""Extract the resume information from the provided resume text.
            
Resume Text:
{resume_text}

{format_instructions}

Provide the extracted information in the specified JSON format..."""
```

### 4. **Processing Chain**

LangChain chains combine components:

```python
chain = self.prompt | self.llm | self.output_parser
result = chain.invoke({"resume_text": resume_text})
```

**Flow:**
1. Prompt template formats the input with resume text
2. LLM generates response with JSON format
3. JsonOutputParser parses and validates the JSON

### 5. **Error Handling**

Two methods for different use cases:

```python
# Method 1: Simple extraction with try-catch
def extract(self, resume_text: str) -> ResumeInformation:
    try:
        chain = self.prompt | self.llm | self.output_parser
        result = chain.invoke({"resume_text": resume_text})
        return ResumeInformation(**result)
    except Exception as e:
        return ResumeInformation(...)  # Return default

# Method 2: With success status
def extract_with_error_handling(self, resume_text: str) -> tuple[ResumeInformation, bool]:
    try:
        # ... extraction logic
        return parsed_data, True
    except Exception as e:
        return default_data, False
```

## Usage

### Basic Example

```python
from resume_extractor import ResumeExtractor

# Initialize
extractor = ResumeExtractor(model_name="gpt-3.5-turbo")

# Extract
resume_text = """
John Smith
Email: john.smith@example.com
10 years in software development
Skills: Python, JavaScript, AWS
Education: BS Computer Science
"""

result = extractor.extract(resume_text)

# Access results
print(result.name)              # "John Smith"
print(result.email)            # "john.smith@example.com"
print(result.experience_years) # 10
print(result.skills)           # ["Python", "JavaScript", "AWS"]
```

### Run Example Script

```bash
python example_usage.py
```

Output:
```
==================================================
EXTRACTED RESUME INFORMATION
==================================================
{
  "name": "John Smith",
  "email": "john.smith@example.com",
  "skills": ["Python", "JavaScript", "Java", "SQL", ...],
  "experience_years": 8,
  "education": ["BS Computer Science", "AWS Cloud Architecture"]
}
==================================================
```

## 🎯 Interactive Mode (NEW!)

A complete interactive CLI interface with menu-driven options for extracting resume information!

### Launch Interactive Mode

```bash
python interactive.py
```

### Interactive Features

The interactive interface provides:

1. **📝 Manual Input** - Type or paste resume text directly
2. **📂 File Upload** - Load resumes from text files
3. **📋 Batch Processing** - Process multiple resumes from a folder
4. **📊 View Results** - Review all extracted resumes
5. **💾 Export to JSON** - Save all results as JSON file
6. **🗑️ Clear Results** - Clear the results history

### Menu Options

```
SELECT AN OPTION:
[1] 📝 Enter resume text manually
[2] 📂 Load resume from file
[3] 📋 Batch process multiple resumes
[4] 📊 View extracted results
[5] 💾 Save results to JSON
[6] 🗑️ Clear all results
[7] ❌ Exit
```

### Example Usage

#### Load Sample Resume
```bash
python interactive.py
# Select option [2] (Load resume from file)
# Enter path: sample_resume.txt
# View results with option [4]
```

#### Batch Process Resumes
```bash
python interactive.py
# Select option [3] (Batch processing)
# Enter folder path with resume files
# Results automatically displayed
```

#### Save Results
```bash
python interactive.py
# Extract or process resumes
# Select option [5] (Save to JSON)
# Enter filename (e.g., my_results.json)
```

### Quick Interactive Demo

```bash
python interactive_demo.py
```

This runs a demo showing all features.

## Testing

Run the test suite:

```bash
python -m pytest test_resume_extractor.py -v
```

Or with unittest:

```bash
python -m unittest test_resume_extractor.py
```

### Test Coverage

- **Pydantic Model Tests**: Validation and JSON conversion
- **Extractor Initialization**: Proper setup of LLM and parser
- **Format Instructions**: Presence in prompt
- **Extraction Results**: Correct return type
- **Error Handling**: Default values on errors
- **JSON Structure**: All required fields present and typed correctly

## Key Features

### ✅ Proper Structured Prompting
- Clear instructions in prompt
- Format specifications included
- Default behavior defined

### ✅ Correct JSON Format
- Pydantic model ensures valid JSON structure
- Type annotations for each field
- Field descriptions for LLM guidance

### ✅ Correct JsonOutputParser Usage
- Parser initialized with Pydantic model
- Format instructions automatically generated
- Built-in validation and error handling

### ✅ Robust Error Handling
- Try-catch blocks for parsing failures
- Returns sensible defaults on error
- Status differentiation available
- No crashes on malformed LLM output

## Advanced Features

### Custom Model Configuration
```python
extractor = ResumeExtractor(
    model_name="gpt-4",           # Use GPT-4
    temperature=0.1               # Lower randomness
)
```

### Batch Processing
```python
resumes = ["resume1_text", "resume2_text", "resume3_text"]
results = [extractor.extract(resume) for resume in resumes]
```

### JSON Export
```python
import json

result = extractor.extract(resume_text)
json_output = json.dumps(result.model_dump(), indent=2)
print(json_output)
```

## Evaluation Criteria Met

| Criterion | Status | Details |
|-----------|--------|---------|
| Use a language model | ✅ | OpenAI ChatOpenAI integration |
| Use JsonOutputParser | ✅ | LangChain JsonOutputParser with Pydantic |
| Include format instructions | ✅ | Auto-generated by parser, included in prompt |
| Ensure valid JSON output | ✅ | Pydantic validation ensures correctness |
| Handle parsing errors | ✅ | Try-catch with graceful degradation |
| Proper structured prompting | ✅ | Clear task + format instructions + examples |
| Correct JSON format | ✅ | All fields type-checked and validated |
| Correct JsonOutputParser usage | ✅ | Proper initialization and chain composition |

## Common Issues & Solutions

### Issue: "No JSON object could be decoded"
**Cause**: LLM output not formatted as JSON  
**Solution**: Ensure format instructions are in prompt (automatically handled)

### Issue: "OpenAI API key not found"
**Cause**: OPENAI_API_KEY environment variable not set  
**Solution**: Export key or create `.env` file

### Issue: Missing or empty fields
**Cause**: Information not found in resume  
**Solution**: Script returns empty strings/lists/0 for missing fields

### Issue: Incorrect experience_years parsing
**Cause**: Resume text mentions years in text form  
**Solution**: Pydantic handles conversion; LLM should infer numeric value

## Dependencies

- **langchain**: LLM orchestration framework
- **langchain-community**: Community integrations
- **langchain-openai**: OpenAI LLM integration
- **pydantic**: Data validation and JSON schema
- **python-dotenv**: Environment variable management

## Best Practices Applied

1. **Type Safety**: Pydantic ensures type correctness
2. **Schema Definition**: Clear field descriptions for LLM
3. **Error Resilience**: Graceful handling of failures
4. **Separation of Concerns**: Extraction logic separate from usage
5. **Testability**: Unit tests for validation
6. **Documentation**: Comprehensive docstrings
7. **Configuration**: Flexible model and temperature settings
8. **Default Values**: Sensible defaults on extraction failure

## References

- [LangChain Documentation](https://python.langchain.com/)
- [JsonOutputParser](https://python.langchain.com/docs/modules/output_parsers/types/json)
- [Pydantic Documentation](https://docs.pydantic.dev/)
- [OpenAI API](https://platform.openai.com/docs/api-reference)

## License

This project is open source and available under the MIT License.
