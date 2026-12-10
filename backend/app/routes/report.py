from fastapi import APIRouter, HTTPException
from fastapi.responses import Response
from bson import ObjectId
from ..database import submissions, sessions
from ..report_engine import build_pdf

router = APIRouter()

@router.get("/report/{session_id}")
async def download_report(session_id: str):
    session = await sessions.find_one({"_id": ObjectId(session_id)})
    if not session or "scorecard" not in session:
        raise HTTPException(404, "Report not ready")

    sub = await submissions.find_one({"_id": ObjectId(session["submission_id"])})

    transcript = []
    for q in session["questions"]:
        transcript.append({"role": "examiner", "text": q["text"]})
        answer = next((a for a in session["answers"]
                       if a["question_id"] == q["id"]), None)
        if answer:
            transcript.append({"role": "student", "text": answer["transcript"]})

    pdf_bytes = build_pdf(
        sub["student_name"], sub["metrics"],
        session["scorecard"], transcript
    )
    return Response(
        content=pdf_bytes,
        media_type="application/pdf",
        headers={"Content-Disposition": f'attachment; filename="VivaPilot_{session_id}.pdf"'}
    )