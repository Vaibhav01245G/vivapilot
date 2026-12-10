from fastapi import APIRouter, HTTPException
from ..models import StudentSubmission
from ..ast_engine import analyze
from ..database import submissions, tests, sessions
from ..question_engine import generate_questions
from datetime import datetime

router = APIRouter()

@router.post("/submit")
async def submit_code(payload: StudentSubmission):
    # 1. Look up the test to get custom questions
    test = await tests.find_one({"test_code": payload.test_code})
    if not test:
        raise HTTPException(404, "Invalid Test Code provided.")
        
    custom_qs = test.get("custom_questions", [])

    # 2. Analyze the student's code
    try:
        metrics = analyze(payload.code, payload.language)
    except Exception as e:
        raise HTTPException(400, str(e))

    # 3. Generate questions BEFORE saving
    questions = generate_questions(metrics, custom_qs)
    q_dicts = [q.model_dump() for q in questions]

    # 4. Save the submission to the database (with questions included)
    doc = {
        "student_name": payload.student_name,
        "enrollment_no": payload.enrollment_no,
        "test_code": payload.test_code,
        "code": payload.code,
        "language": payload.language,
        "metrics": metrics,
        "questions": q_dicts,
        "created_at": datetime.utcnow(),
    }
    result = await submissions.insert_one(doc)
    
    # 5. Create the Viva session
    session_doc = {
        "submission_id": str(result.inserted_id),
        "student_name": payload.student_name,
        "questions": q_dicts,
        "answers": [],
        "status": "active",
        "started_at": datetime.utcnow(),
    }
    session_result = await sessions.insert_one(session_doc)

    # 6. Send everything back to the frontend
    return {
        "submission_id": str(result.inserted_id),
        "session_id": str(session_result.inserted_id),
        "questions": q_dicts,
        "metrics": metrics
    }