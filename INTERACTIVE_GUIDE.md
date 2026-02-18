# 🎯 Quick Start Guide - Interactive Mode

## 🚀 Launch the Interactive Application

```bash
python interactive.py
```

## 📋 Main Menu Options

### 1️⃣ **Enter Resume Text Manually** (Option 1)
- Paste or type your resume directly into the application
- Press `Ctrl+D` (Linux/Mac) or `Ctrl+Z + Enter` (Windows) to finish
- Or type `END` on a new line to complete input
- Information is automatically extracted

### 2️⃣ **Load Resume from File** (Option 2)
- Specify a file path (e.g., `resume.txt`, `./resumes/john.txt`)
- Supports `.txt`, `.md`, and `.pdf` files
- Automatically extracts and displays results

### 3️⃣ **Batch Process Multiple Resumes** (Option 3)
- Provide a folder path containing multiple resume files
- App automatically processes all resumes in the folder
- Results are accumulated for viewing

### 4️⃣ **View Extracted Results** (Option 4)
- See all previously extracted resumes
- Displays: Name, Email, Experience, and Success Status
- Results persist until you clear them (Option 6)

### 5️⃣ **Save Results to JSON** (Option 5)
- Saves all extracted data to a JSON file
- Default filename: `results.json`
- Can specify custom filename
- Includes resume previews and extraction success/failure status

### 6️⃣ **Clear All Results** (Option 6)
- Removes all stored extraction results
- Asks for confirmation before clearing
- Useful for starting fresh

### 7️⃣ **Exit** (Option 7)
- Closes the application gracefully
- Unsaved results are lost (use Option 5 to save first)

---

## 💡 Usage Examples

### Example 1: Quick Test with Sample Resume
```bash
$ python interactive.py

SELECT AN OPTION:
[1] 📝 Enter resume text manually
[2] 📂 Load resume from file
[3] 📋 Batch process multiple resumes
[4] 📊 View extracted results
[5] 💾 Save results to JSON
[6] 🗑️ Clear all results
[7] ❌ Exit

Enter your choice (1-7): 2
📂 LOAD RESUME FROM FILE
Enter file path: sample_resume.txt
✅ Successfully loaded 1587 characters

🔄 Extracting information...
[extraction results displayed]

Press Enter to continue...
```

### Example 2: Manual Input
```
Enter your choice (1-7): 1
📝 ENTER RESUME TEXT
(Type your resume text. Press Ctrl+D when done, or type 'END' on new line)

John Doe
john@example.com
5 years experience
Skills: Python, JavaScript, React

END

[extraction results displayed]
```

### Example 3: Batch Processing
```
Enter your choice (1-7): 3
📋 BATCH PROCESS RESUMES
Enter folder path containing resume files: ./resumes

🔄 Found 3 resume file(s). Processing...

[1/3] Processing: john_resume.txt
     ✅ Name: John Smith
     ✅ Email: john.smith@example.com

[2/3] Processing: jane_resume.txt
     ✅ Name: Jane Doe
     ✅ Email: jane.doe@example.com

[3/3] Processing: bob_resume.txt
     ✅ Name: Bob Wilson
     ✅ Email: bob@example.com

✅ Batch processing complete! (3 results stored)
```

### Example 4: Save Results
```
Enter your choice (1-7): 5
💾 SAVE RESULTS
Enter filename (default: results.json): my_extracted_resumes.json

✅ Results saved to 'my_extracted_resumes.json'
   Total records: 3
   File size: 1245 bytes
```

---

## 📊 Output Format

Each extraction returns JSON with this structure:

```json
{
  "name": "John Smith",
  "email": "john.smith@example.com",
  "skills": ["Python", "JavaScript", "React", "Docker"],
  "experience_years": 8,
  "education": ["BS Computer Science", "AWS Certification"]
}
```

---

## ⚙️ Configuration

### Using Groq API
```bash
# Add to .env
GROQ_API_KEY=gsk_your_groq_api_key
```

### Using OpenAI API
```bash
# Add to .env
OPENAI_API_KEY=sk_your_openai_api_key
```

**Note:** Without a valid API key, the app still works but returns empty extraction results (useful for testing UI/functionality).

---

## 🧪 Testing

### Run Demo
```bash
python interactive_demo.py
```

### Run Unit Tests
```bash
python -m unittest test_resume_extractor.py -v
```

---

## 🛠️ Keyboard Shortcuts

| Task | Action |
|------|--------|
| Finish manual input (Linux/Mac) | `Ctrl+D` |
| Finish manual input (Windows) | `Ctrl+Z` then `Enter` |
| Skip to next line | `Enter` |
| Cancel and return to menu | `Ctrl+C` |
| Clear screen | `Ctrl+L` (bash) |

---

## 📁 File Structure

```
Resume-Information-Extractor-JsonOutputParser-/
├── interactive.py              # Main interactive CLI
├── interactive_demo.py          # Quick demo script
├── resume_extractor.py          # Core extraction logic
├── example_usage.py             # Non-interactive example
├── test_resume_extractor.py     # Unit tests
├── sample_resume.txt            # Sample resume file
├── requirements.txt             # Python dependencies
├── .env.example                 # Environment template
└── README.md                    # Full documentation
```

---

## 🐛 Troubleshooting

### Issue: "API key not configured properly"
**Solution:** This is just a warning. The app still works for testing. Add a valid API key to `.env` for real extraction.

### Issue: "Invalid folder path"
**Solution:** Make sure the folder path exists and is readable. Use absolute or relative path correctly.

### Issue: "File not found"
**Solution:** Double-check the file path. Can use `.` for current directory or full paths.

### Issue: Characters cut off during input
**Solution:** This is a display issue. Just continue typing - all input is captured correctly.

---

## 📞 Support

For issues or questions:
1. Check README.md for detailed documentation
2. Review sample_resume.txt for expected format
3. Run tests: `python -m unittest test_resume_extractor.py`
4. Try demo: `python interactive_demo.py`

---

## 🎉 You're All Set!

Start using the interactive Resume Extractor:
```bash
python interactive.py
```

Enjoy! 🚀
