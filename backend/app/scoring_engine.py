import json
import google.generativeai as genai
from .config import settings
from .models import ScoreCard

RUBRIC_PROMPT = """Score this student answer in a programming viva.
Question: {q}
Student answer: {a}
Code complexity level: {cc}

Return ONLY valid JSON:
{{"depth": 0-10, "logic": 0-10, "articulation": 0-10, "feedback": "one line"}}
"""

def score_answer(question: str, answer: str, complexity: int) -> dict:
    if settings.gemini_api_key:
        try:
            model = genai.GenerativeModel("gemini-1.5-flash-latest")
            resp = model.generate_content(
                RUBRIC_PROMPT.format(q=question, a=answer, cc=complexity),
                generation_config={"temperature": 0.3}
            )
            raw = resp.text.strip().strip("```json").strip("```").strip()
            return json.loads(raw)
        except Exception as e:
            print(f"[scoring] LLM failed: {e}")

    words = len(answer.split())
    logic = min(10, max(2, words // 8))
    depth = min(10, max(2, words // 10))
    artic = min(10, max(3, 5 if 20 <= words <= 200 else 3))
    return {"depth": depth, "logic": logic, "articulation": artic, "feedback": "Evaluated heuristically."}

def aggregate_scores(answer_scores: list[dict], metrics: dict) -> ScoreCard:
    if not answer_scores:
        answer_scores = [{"depth": 0, "logic": 0, "articulation": 0, "feedback": ""}]
    avg = lambda k: round(sum(s[k] for s in answer_scores) / len(answer_scores), 1)

    logic = avg("logic")
    depth = avg("depth")
    artic = avg("articulation")

    if metrics["cyclomatic_complexity"] >= 6 and depth < 4:
        risk = "high"
    elif metrics["cyclomatic_complexity"] >= 4 and depth < 6:
        risk = "medium"
    else:
        risk = "low"

    feedback = [s["feedback"] for s in answer_scores if s.get("feedback")]
    return ScoreCard(
        logic_score=logic, depth_score=depth,
        articulation_score=artic, plagiarism_risk=risk,
        feedback=feedback
    )