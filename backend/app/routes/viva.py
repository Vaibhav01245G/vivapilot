import base64
from fastapi import APIRouter, HTTPException, UploadFile, File, Form
from ..models import AnswerPayload
from ..database import submissions, sessions
from ..question_engine import generate_questions
from ..speech_engine import transcribe, synthesize
from ..scoring_engine import score_answer, aggregate_scores
from bson import ObjectId
from datetime import datetime

router = APIRouter()

@router.post("/viva/start/{submission_id}")
async def start_viva(submission_id: str):
    sub = await submissions.find_one({"_id": ObjectId(submission_id)})
    if not sub:
        raise HTTPException(404, "Submission not found")

    questions = generate_questions(sub["metrics"])
    q_dicts = [q.model_dump() for q in questions]

    session_doc = {
        "submission_id": submission_id,
        "student_name": sub["student_name"],
        "questions": q_dicts,
        "answers": [],
        "status": "active",
        "started_at": datetime.utcnow(),
    }
    result = await sessions.insert_one(session_doc)

    return {
        "session_id": str(result.inserted_id),
        "questions": q_dicts,
        "metrics": sub["metrics"]
    }

@router.post("/viva/tts")
async def text_to_speech(text: str = Form(...)):
    audio = await synthesize(text)
    return {"audio_b64": base64.b64encode(audio).decode()}

@router.post("/viva/answer")
async def submit_answer(payload: AnswerPayload):
    session = await sessions.find_one({"_id": ObjectId(payload.session_id)})
    if not session:
        raise HTTPException(404, "Session not found")

    question = next((q for q in session["questions"] if q["id"] == payload.question_id), None)
    if not question:
        raise HTTPException(404, "Question not found")

    sub = await submissions.find_one({"_id": ObjectId(session["submission_id"])})
    complexity = sub["metrics"]["cyclomatic_complexity"]

    score = score_answer(question["text"], payload.transcript, complexity)

    await sessions.update_one(
        {"_id": ObjectId(payload.session_id)},
        {"$push": {"answers": {
            "question_id": payload.question_id,
            "transcript": payload.transcript,
            "score": score,
            "duration": payload.duration_sec,
            "timestamp": datetime.utcnow(),
        }}}
    )
    return {"score": score}

@router.post("/viva/transcribe")
async def transcribe_audio(audio: UploadFile = File(...)):
    data = await audio.read()
    try:
        text = await transcribe(data)
    except Exception as e:
        raise HTTPException(500, f"Transcription failed: {e}")
    return {"transcript": text}

@router.post("/viva/finish/{session_id}")
async def finish_viva(session_id: str):
    session = await sessions.find_one({"_id": ObjectId(session_id)})
    if not session:
        raise HTTPException(404, "Session not found")

    sub = await submissions.find_one({"_id": ObjectId(session["submission_id"])})
    answer_scores = [a["score"] for a in session.get("answers", [])]
    scorecard = aggregate_scores(answer_scores, sub["metrics"])

    await sessions.update_one(
        {"_id": ObjectId(session_id)},
        {"$set": {"scorecard": scorecard.model_dump(), "status": "completed"}}
    )
    return {"scorecard": scorecard.model_dump()}