from pydantic import BaseModel, Field
from typing import List, Optional, Literal

# --- Models for Admin/Teacher ---
class TestCreate(BaseModel):
    title: str
    problem_statement: str
    constraints: str
    custom_questions: List[str] = []

# --- Models for Student ---
class StudentSubmission(BaseModel):
    student_name: str
    enrollment_no: str
    semester: str = ""
    section: str = ""
    year: str = ""
    test_code: str
    code: str
    language: str = "python"

class Hotspot(BaseModel):
    line: int
    type: str
    snippet: str

class ASTMetrics(BaseModel):
    cyclomatic_complexity: int
    max_loop_depth: int
    has_recursion: bool
    function_names: List[str]
    hotspots: List[Hotspot]
    line_count: int

class Question(BaseModel):
    id: str
    text: str
    anchor_line: int
    type: Literal["conceptual", "edge_case", "what_if"]

class AnswerPayload(BaseModel):
    session_id: str
    question_id: str
    transcript: str
    duration_sec: float = 0.0

class ScoreCard(BaseModel):
    logic_score: float
    depth_score: float
    articulation_score: float
    plagiarism_risk: Literal["low", "medium", "high"]
    feedback: List[str]