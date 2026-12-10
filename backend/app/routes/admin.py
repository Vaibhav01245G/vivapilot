from fastapi import APIRouter, HTTPException
from ..models import TestCreate
from ..database import tests
import random, string
from datetime import datetime

router = APIRouter()

def generate_code():
    return "TEST-" + ''.join(random.choices(string.ascii_uppercase + string.digits, k=4))

@router.post("/admin/create-test")
async def create_test(payload: TestCreate):
    test_code = generate_code()
    doc = {
        "test_code": test_code,
        "title": payload.title,
        "problem_statement": payload.problem_statement,
        "constraints": payload.constraints,
        "custom_questions": payload.custom_questions,
        "created_at": datetime.utcnow()
    }
    await tests.insert_one(doc)
    return {"test_code": test_code, "message": "Test created successfully"}

@router.get("/admin/test/{test_code}")
async def get_test(test_code: str):
    test = await tests.find_one({"test_code": test_code})
    if not test:
        raise HTTPException(404, "Invalid Test Code")
    test["_id"] = str(test["_id"])
    return test