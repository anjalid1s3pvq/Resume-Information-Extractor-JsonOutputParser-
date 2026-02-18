"""
Interactive CLI for Resume Information Extractor
Provides a user-friendly interface for extracting resume information
"""

import os
import json
import sys
from pathlib import Path
from resume_extractor import ResumeExtractor, ResumeInformation


class InteractiveResumeExtractor:
    """Interactive interface for resume extraction"""
    
    def __init__(self):
        """Initialize the interactive extractor"""
        try:
            self.extractor = ResumeExtractor()
            self.api_available = True
        except Exception as e:
            print(f"\n⚠️  Warning: API key not configured properly")
            print(f"   {str(e)}")
            print("\n   The app will still work for testing, but extraction won't return real data.")
            print("   Please configure your API key in .env to enable real extraction.\n")
            # Create a mock extractor that returns default values
            self.extractor = None
            self.api_available = False
        
        self.results = []
    
    def clear_screen(self):
        """Clear terminal screen"""
        os.system("clear" if os.name == "posix" else "cls")
    
    def print_header(self):
        """Print application header"""
        print("\n" + "="*60)
        print(" " * 15 + "📄 RESUME INFORMATION EXTRACTOR 📄")
        print("="*60 + "\n")
    
    def print_menu(self):
        """Display main menu"""
        print("SELECT AN OPTION:")
        print("[1] 📝 Enter resume text manually")
        print("[2] 📂 Load resume from file")
        print("[3] 📋 Batch process multiple resumes")
        print("[4] 📊 View extracted results")
        print("[5] 💾 Save results to JSON")
        print("[6] 🗑️  Clear all results")
        print("[7] ❌ Exit\n")
    
    def input_resume_manually(self) -> str:
        """Get resume text from user input"""
        print("📝 ENTER RESUME TEXT")
        print("-" * 60)
        print("(Type your resume text. Press Ctrl+D when done, or type 'END' on new line)\n")
        
        lines = []
        try:
            while True:
                line = input()
                if line.strip().upper() == "END":
                    break
                lines.append(line)
        except EOFError:
            pass
        
        resume_text = "\n".join(lines)
        
        if not resume_text.strip():
            print("❌ Error: No text provided!")
            return ""
        
        return resume_text
    
    def load_resume_from_file(self) -> str:
        """Load resume from file"""
        print("📂 LOAD RESUME FROM FILE")
        print("-" * 60)
        file_path = input("Enter file path: ").strip()
        
        if not file_path:
            print("❌ No path provided!")
            return ""
        
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                resume_text = f.read()
            
            if not resume_text.strip():
                print("❌ Error: File is empty!")
                return ""
            
            print(f"✅ Successfully loaded {len(resume_text)} characters\n")
            return resume_text
        
        except FileNotFoundError:
            print(f"❌ Error: File '{file_path}' not found!")
            return ""
        except Exception as e:
            print(f"❌ Error reading file: {str(e)}")
            return ""
    
    def extract_and_display(self, resume_text: str, source: str = "Manual Input"):
        """Extract information and display results"""
        print("\n🔄 Extracting information...")
        print("-" * 60)
        
        if not self.api_available:
            print("\n⚠️  API not configured - showing default extraction format\n")
            result = ResumeInformation(
                name="",
                email="",
                skills=[],
                experience_years=0,
                education=[]
            )
            success = False
        else:
            result, success = self.extractor.extract_with_error_handling(resume_text)
        
        # Store result
        self.results.append({
            "source": source,
            "resume_text": resume_text[:100] + "..." if len(resume_text) > 100 else resume_text,
            "data": result.model_dump(),
            "success": success
        })
        
        # Display result
        self._display_result(result, success)
    
    def _display_result(self, result: ResumeInformation, success: bool):
        """Display extracted result"""
        status = "✅ SUCCESS" if success else "⚠️  PARTIAL (API Error)"
        
        print(f"\n{status}")
        print("-" * 60)
        print("\nEXTRACTED INFORMATION:")
        print("-" * 60)
        print(f"Name:              {result.name or '(not found)'}")
        print(f"Email:             {result.email or '(not found)'}")
        print(f"Experience:        {result.experience_years} years")
        print(f"Skills:            {', '.join(result.skills) if result.skills else '(none found)'}")
        print(f"Education:         {', '.join(result.education) if result.education else '(none found)'}")
        print("\nJSON Format:")
        print("-" * 60)
        print(json.dumps(result.model_dump(), indent=2))
        print("-" * 60)
    
    def batch_process(self):
        """Process multiple resumes from files"""
        print("\n📋 BATCH PROCESS RESUMES")
        print("-" * 60)
        folder_path = input("Enter folder path containing resume files: ").strip()
        
        if not folder_path or not os.path.isdir(folder_path):
            print("❌ Error: Invalid folder path!")
            return
        
        files = [f for f in os.listdir(folder_path) 
                if f.endswith(('.txt', '.md', '.pdf'))]
        
        if not files:
            print("❌ No resume files found in folder!")
            return
        
        print(f"\n🔄 Found {len(files)} resume file(s). Processing...")
        print("-" * 60)
        
        for i, filename in enumerate(files, 1):
            filepath = os.path.join(folder_path, filename)
            
            try:
                with open(filepath, "r", encoding="utf-8") as f:
                    resume_text = f.read()
                
                print(f"\n[{i}/{len(files)}] Processing: {filename}")
                
                if not self.api_available:
                    result = ResumeInformation(
                        name="",
                        email="",
                        skills=[],
                        experience_years=0,
                        education=[]
                    )
                    success = False
                else:
                    result, success = self.extractor.extract_with_error_handling(resume_text)
                
                # Store result
                self.results.append({
                    "source": filename,
                    "resume_text": resume_text[:100] + "...",
                    "data": result.model_dump(),
                    "success": success
                })
                
                print(f"     ✅ Name: {result.name or '(not found)'}")
                print(f"     ✅ Email: {result.email or '(not found)'}")
            
            except Exception as e:
                print(f"     ❌ Error: {str(e)}")
        
        print("\n" + "-" * 60)
        print(f"✅ Batch processing complete! ({len(self.results)} results stored)")
    
    def view_results(self):
        """View all extracted results"""
        print("\n📊 EXTRACTED RESULTS")
        print("-" * 60)
        
        if not self.results:
            print("No results yet. Extract some resumes first!\n")
            return
        
        for i, result in enumerate(self.results, 1):
            print(f"\n[Result {i}] Source: {result['source']}")
            print(f"Status: {'✅ Success' if result['success'] else '⚠️  Partial'}")
            print(f"Name: {result['data']['name'] or '(not found)'}")
            print(f"Email: {result['data']['email'] or '(not found)'}")
            print(f"Experience: {result['data']['experience_years']} years")
            print("-" * 60)
    
    def save_results(self):
        """Save results to JSON file"""
        print("\n💾 SAVE RESULTS")
        print("-" * 60)
        
        if not self.results:
            print("No results to save!\n")
            return
        
        filename = input("Enter filename (default: results.json): ").strip()
        if not filename:
            filename = "results.json"
        
        try:
            # Prepare data for JSON serialization
            data_to_save = []
            for result in self.results:
                data_to_save.append({
                    "source": result["source"],
                    "resume_preview": result["resume_text"],
                    "extracted_data": result["data"],
                    "extraction_success": result["success"]
                })
            
            with open(filename, "w") as f:
                json.dump(data_to_save, f, indent=2)
            
            print(f"\n✅ Results saved to '{filename}'")
            print(f"   Total records: {len(self.results)}")
            print(f"   File size: {os.path.getsize(filename)} bytes\n")
        
        except Exception as e:
            print(f"\n❌ Error saving file: {str(e)}\n")
    
    def clear_results(self):
        """Clear all stored results"""
        if not self.results:
            print("\nNo results to clear!\n")
            return
        
        confirmed = input("\n⚠️  Clear all results? (yes/no): ").strip().lower()
        if confirmed == "yes":
            self.results = []
            print("✅ Results cleared!\n")
        else:
            print("Cancelled.\n")
    
    def run(self):
        """Run the interactive application"""
        self.clear_screen()
        
        while True:
            self.print_header()
            self.print_menu()
            
            choice = input("Enter your choice (1-7): ").strip()
            
            if choice == "1":
                resume_text = self.input_resume_manually()
                if resume_text:
                    self.extract_and_display(resume_text, "Manual Input")
            
            elif choice == "2":
                resume_text = self.load_resume_from_file()
                if resume_text:
                    self.extract_and_display(resume_text, "File Input")
            
            elif choice == "3":
                self.batch_process()
            
            elif choice == "4":
                self.view_results()
            
            elif choice == "5":
                self.save_results()
            
            elif choice == "6":
                self.clear_results()
            
            elif choice == "7":
                print("\n👋 Thank you for using Resume Extractor!")
                print("Goodbye!\n")
                sys.exit(0)
            
            else:
                print("\n❌ Invalid choice! Please enter a number between 1 and 7.\n")
            
            input("\nPress Enter to continue...")


def main():
    """Main entry point"""
    try:
        app = InteractiveResumeExtractor()
        app.run()
    except KeyboardInterrupt:
        print("\n\n❌ Application interrupted by user.")
        print("Goodbye!\n")
        sys.exit(0)


if __name__ == "__main__":
    main()
