from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn

def create_report():
    doc = Document()

    # Set standard 1-inch margins
    for section in doc.sections:
        section.top_margin = Inches(1)
        section.bottom_margin = Inches(1)
        section.left_margin = Inches(1)
        section.right_margin = Inches(1)

    # Set default font to Times New Roman 12pt
    style = doc.styles['Normal']
    style.font.name = 'Times New Roman'
    style.font.size = Pt(12)
    style.element.rPr.rFonts.set(qn('w:eastAsia'), 'Times New Roman')

    def add_chapter(title):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run(title)
        run.bold = True
        run.font.size = Pt(14) # 14pt for Chapter Names
        run.font.name = 'Times New Roman'
        doc.add_page_break()

    def add_heading1(text):
        p = doc.add_paragraph()
        run = p.add_run(text)
        run.bold = True
        run.font.size = Pt(16) # 16pt for Main Headings
        run.font.name = 'Times New Roman'

    def add_heading2(text):
        p = doc.add_paragraph()
        run = p.add_run(text)
        run.bold = True
        run.font.size = Pt(14) # 14pt for Sub Headings
        run.font.name = 'Times New Roman'

    def add_body(text):
        p = doc.add_paragraph(text)
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.line_spacing = 1.5

    # --- COVER PAGE ---
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("VIVAPILOT: AN AUTONOMOUS AI-POWERED ORAL CODE EXAMINER & SOCRATIC EVALUATION SYSTEM")
    run.bold = True
    run.font.size = Pt(16)

    doc.add_paragraph("A Minor Project-I Report Submitted in Partial fulfillment for the award of Bachelor of Technology in Department of CSE-AIML\nSubmitted to\nRAJIV GANDHI PROUDYOGIKI VISHWAVIDYALAYA\nBHOPAL (M.P)").alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    doc.add_paragraph("\n[INSERT LNCT LOGO HERE]\n")
    doc.add_paragraph("MINOR PROJECT-I REPORT").alignment = WD_ALIGN_PARAGRAPH.CENTER
    doc.add_paragraph("Submitted by\nVanish Borkar [0103AL241440]\nVaibhav Prasad [0103AL241438]").alignment = WD_ALIGN_PARAGRAPH.CENTER
    doc.add_paragraph("Under the supervision of\nProf. Satyendra Vishwakarma\nAssistant Professor").alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    doc.add_paragraph("\n[INSERT RGPV LOGO HERE]\n")
    doc.add_paragraph("Department of CSE-AIML, Lakshmi Narain College of Technology, Bhopal (M.P.)\nSession 2025-26").alignment = WD_ALIGN_PARAGRAPH.CENTER
    doc.add_page_break()

    # --- CHAPTER 1 ---
    add_chapter("CHAPTER 1\nINTRODUCTION")
    add_heading1("1.1 Introduction")
    add_body("With the rapid rise of Generative AI tools such as ChatGPT and GitHub Copilot, students can now produce working code in seconds without truly understanding its algorithmic decisions, complexity, or edge cases. Existing online judge platforms (like LeetCode or HackerRank) rely primarily on unit tests and automated test cases. They cannot measure a student's real comprehension or their ability to explain why their code works.")
    add_body("VivaPilot addresses this critical gap in educational technology (EdTech) by providing an autonomous, voice-based oral examination platform. The system analyses submitted code using Abstract Syntax Tree (AST) parsing and conducts an interactive, Socratic viva grounded in that specific code.")
    
    add_heading2("1.1.1 The Socratic Method in Computer Science")
    add_body("The Socratic method involves teaching through asking probing questions rather than providing direct answers. In the context of programming, VivaPilot acts as an automated examiner. Instead of just marking a test case as 'failed', it asks the student: 'Why did you choose a nested loop here? What is the time complexity of this specific block?'")
    
    add_heading2("1.1.2 Generative AI and Voice Technology")
    add_body("By integrating state-of-the-art Large Language Models (LLMs) with Speech-to-Text (Whisper) and Text-to-Speech (Edge-TTS) engines, VivaPilot simulates a real, face-to-face viva experience. The student speaks their answer, the AI transcribes it, evaluates the conceptual depth, and determines the next logical question to ask.")

    add_heading1("1.2 Problem Statement")
    add_body("In large institutions such as LNCT Bhopal, a practical batch of 60 to 75 students is evaluated by one or two faculty members in about two hours, leaving roughly 90 seconds per student. This causes subjective grading, rote questioning, and an inability to detect AI-assisted plagiarism. Students preparing for campus placements also lack an objective platform for practicing live technical interviews with instant feedback.")
    add_body("VivaPilot solves this by providing an automated platform that:\n1. Detects if a student actually understands the code they submitted.\n2. Scales the evaluation process so teachers can handle large batches.\n3. Provides students with instant, objective feedback on their articulation and logic.")

    # --- CHAPTER 2 ---
    add_chapter("CHAPTER 2\nLITERATURE SURVEY")
    add_heading1("2.1 Existing Systems")
    add_body("Currently, the market is dominated by platforms that focus on competitive programming and automated test-case evaluation. LeetCode and HackerRank are excellent for checking if a program produces the correct output. However, they are completely blind to code structure, plagiarism (if the logic is unique but AI-generated), and articulation. Traditional viva is conducted manually by teachers, which is highly subjective and impossible to scale.")
    add_heading1("2.2 Research Papers and Technologies")
    add_body("1. McCabe, T. J. (1976). 'A Complexity Measure.' This foundational paper introduced cyclomatic complexity, which is central to VivaPilot's AST analysis engine.\n2. Radford, A., et al. (2023). 'Robust Speech Recognition via Large-Scale Weak Supervision (Whisper).' OpenAI's Whisper model is used in this project to transcribe student speech accurately.\n3. Large Language Models (LLMs): The use of Gemini models for code explanation and generating follow-up questions.")

    # --- CHAPTER 3 ---
    add_chapter("CHAPTER 3\nMAJOR OBJECTIVE & SCOPE OF PROJECT")
    add_heading1("3.1 Project Objectives")
    add_body("The primary objectives of VivaPilot are:\n1. Syntactic Program Analysis: Traverse the Abstract Syntax Tree (AST) to compute cyclomatic complexity, loop nesting depth, and recursion.\n2. Hotspot Detection: Identify key decision points as anchors for questioning.\n3. Grounded Socratic Questions: Generate conceptual, edge-case, and 'What-If' questions tied to specific lines of the submitted code.\n4. Speech-to-Speech Viva: Simulate a live viva using Whisper speech-to-text and neural text-to-speech.\n5. Cognitive Scoring: Compare verbal explanations against code sophistication to produce an automated diagnostic scorecard.")

    add_heading1("3.2 Scope of the Project")
    add_body("The scope of this Minor Project is strictly defined for the V Semester submission. Included: Web-based IDE, AST parsing for Python, Language selection, AI voice interaction, Admin portal for teachers, and PDF report generation. Excluded (Future Scope): Gaze tracking and live proctoring.")

    # --- CHAPTER 4 ---
    add_chapter("CHAPTER 4\nPROBLEM ANALYSIS AND REQUIREMENT SPECIFICATION")
    add_heading1("4.1 Problem Analysis")
    add_body("The core problem is evaluating a student's understanding of code, not just their ability to write it. The system must be able to read the code, find the most complex parts, and dynamically generate questions about those parts while listening to the student's verbal response.")
    add_heading1("4.2 Functional Requirements")
    add_body("1. Admin Portal: Teachers must be able to create tests, define problem statements, and add custom questions.\n2. Student Login: Students must log in using a unique Test Code.\n3. Code Editor: A fully functional Monaco code editor.\n4. Voice Interface: The system must speak questions aloud and record student answers.\n5. Evaluation Engine: The backend must score the transcript and generate a PDF report.")

    # --- CHAPTER 5 ---
    add_chapter("CHAPTER 5\nDETAILED DESIGN")
    add_heading1("5.1 System Architecture")
    add_body("VivaPilot is organized into four modular sub-systems:\n1. AST Analysis Engine: Uses Python’s ast module to extract structure.\n2. Socratic Question Synthesizer: Maps hotspots to question templates using Gemini LLM.\n3. Speech Processing Pipeline: Captures audio via the Web Audio API, transcribes with Whisper, and speaks through Edge-TTS.\n4. Evaluation & Provenance Engine: Matches transcripts to rubrics and flags AI-plagiarism risk.")
    add_body("[INSERT ARCHITECTURE DIAGRAM HERE]")

    # --- CHAPTER 6 ---
    add_chapter("CHAPTER 6\nHARDWARE/SOFTWARE PLATFORM ENVIRONMENT")
    add_heading1("6.1 Hardware Requirements")
    add_body("Processor: Intel Core i3 or higher. RAM: 8 GB minimum (16 GB recommended). Microphone: Required for voice recording. Audio Output: Speakers or Headphones.")
    add_heading1("6.2 Software Requirements")
    add_body("Operating System: Windows 10/11. Languages: Python 3.10+, JavaScript. Frameworks: FastAPI, React.js, Tailwind CSS. Database: MongoDB Atlas. AI & Audio Libraries: Faster-Whisper, Edge-TTS, Google Gemini API.")

    # --- CHAPTER 7 ---
    add_chapter("CHAPTER 7\nSNAPSHOTS OF INPUT & OUTPUT")
    add_body("[PASTE SCREENSHOT OF ADMIN PORTAL HERE]\nFig 7.1: Teacher Admin Portal for creating a test.")
    add_body("[PASTE SCREENSHOT OF STUDENT LOGIN HERE]\nFig 7.2: Secure Student Login.")
    add_body("[PASTE SCREENSHOT OF CODE EDITOR HERE]\nFig 7.3: Split-screen workspace.")
    add_body("[PASTE SCREENSHOT OF VIVA ROOM HERE]\nFig 7.4: The interactive Viva room.")
    add_body("[PASTE SCREENSHOT OF PDF REPORT HERE]\nFig 7.5: The automated diagnostic PDF report.")

    # --- CHAPTER 8 ---
    add_chapter("CHAPTER 8\nCODING")
    add_heading1("8.1 AST Analysis Engine (Python)")
    add_body("import ast\n\nclass ASTAnalyzer(ast.NodeVisitor):\n    def __init__(self):\n        self.complexity = 1\n        self.max_depth = 0\n        self.current_depth = 0\n\n    def _enter_control(self, node):\n        self.complexity += 1\n        self.current_depth += 1\n        self.max_depth = max(self.max_depth, self.current_depth)\n        self.generic_visit(node)\n        self.current_depth -= 1\n\n    def visit_If(self, node): self._enter_control(node)\n    def visit_While(self, node): self._enter_control(node)\n    def visit_For(self, node): self._enter_control(node)")
    add_heading1("8.2 Socratic Question Generation")
    add_body("def generate_questions(metrics: dict, custom_questions: list = []):\n    prompt = f'You are an examiner. The student code has complexity {metrics[\"cyclomatic_complexity\"]}...'\n    model = genai.GenerativeModel('gemini-1.5-flash')\n    resp = model.generate_content(prompt)\n    return json.loads(resp.text)")

    # --- CHAPTER 9 ---
    add_chapter("CHAPTER 9\nPROJECT LIMITATION AND FUTURE SCOPE")
    add_heading1("9.1 Limitations")
    add_body("1. Polyglot AST Parsing: Currently, deep AST analysis is only implemented for Python.\n2. Network Dependency: The system requires a stable internet connection for APIs.\n3. Audio Quality: Poor microphone quality can impact Whisper's accuracy.")
    add_heading1("9.2 Future Scope")
    add_body("1. Anti-Evasion Guard: Gaze tracking to deter use of other tabs.\n2. Knowledge Tracing: Bayesian knowledge graphs to track competency trends.\n3. Polyglot Support: Full integration of Tree-Sitter for C, C++, and Java.\n4. Research Publication: A paper targeted at IEEE Transactions.")

    # --- CHAPTER 10 ---
    add_chapter("CHAPTER 10\nREFERENCES")
    add_body("1. McCabe, T. J. (1976). 'A Complexity Measure.' IEEE Trans. Softw. Eng., SE-2(4), pp. 308–320.\n2. Radford, A., et al. (2023). 'Robust Speech Recognition via Large-Scale Weak Supervision (Whisper).' Proc. ICML.\n3. European Parliament and Council (2024). 'The Artificial Intelligence Act (EU AI Act).'\n4. Parr, T. (2013). The Definitive ANTLR 4 Reference. Pragmatic Bookshelf.\n5. FastAPI Documentation. (2024). https://fastapi.tiangolo.com/")

    # Save the document
    filename = "VivaPilot_Minor_Project_Report.docx"
    doc.save(filename)
    print(f"Success! Report generated as {filename}")

if __name__ == "__main__":
    create_report()