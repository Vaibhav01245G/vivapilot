import json
import uuid
import google.generativeai as genai
from .config import settings
from .models import Question

if settings.gemini_api_key:
    genai.configure(api_key=settings.gemini_api_key)

PROMPT_TEMPLATE = """You are a strict but fair programming professor conducting an oral viva.
Given these code metrics (student cannot see them):
- Cyclomatic complexity: {cc}
- Max loop nesting depth: {depth}
- Recursion: {rec}
- Functions: {funcs}
- Hotspots: {hotspots}

The teacher requested these specific questions to be asked:
{custom_qs}

Generate exactly 4 Socratic questions in total. You must include the teacher's questions and fill the rest with your own based on the hotspots.
Return ONLY valid JSON array:
[{{"text":"...","anchor_line":N,"type":"conceptual|edge_case|what_if"}}]
"""

def generate_questions(metrics: dict, custom_questions: list = []) -> list[Question]:
    if not settings.gemini_api_key:
        return _fallback_questions(metrics)

    hotspots_str = json.dumps([{"line": h["line"], "type": h["type"]} for h in metrics["hotspots"]])
    qs_str = "\n".join(f"- {q}" for q in custom_questions) if custom_questions else "None specified."
    
    prompt = PROMPT_TEMPLATE.format(
        cc=metrics["cyclomatic_complexity"],
        depth=metrics["max_loop_depth"],
        rec=metrics["has_recursion"],
        funcs=",".join(metrics["function_names"]) or "none",
        hotspots=hotspots_str,
        custom_qs=qs_str
    )
    try:
        # Using the updated model version
        model = genai.GenerativeModel("gemini-1.5-flash-latest")
        resp = model.generate_content(prompt)
        raw = resp.text.strip().strip("```json").strip("```").strip()
        data = json.loads(raw)
        
        # Ensure every question has a valid ID
        final_questions = []
        for q in data[:4]:
            final_questions.append(
                Question(
                    id=str(uuid.uuid4()),
                    text=q["text"],
                    anchor_line=q.get("anchor_line", 1),
                    type=q.get("type", "conceptual")
                )
            )
        return final_questions
    except Exception as e:
        print(f"[question_engine] LLM failed: {e}")
        return _fallback_questions(metrics)

def _fallback_questions(metrics: dict) -> list[Question]:
    return [
        Question(id=str(uuid.uuid4()), text="Walk me through the logic of your code.", anchor_line=1, type="conceptual"),
        Question(id=str(uuid.uuid4()), text="What is the time complexity of this solution?", anchor_line=1, type="conceptual"),
        Question(id=str(uuid.uuid4()), text="What input would cause this code to fail?", anchor_line=1, type="edge_case"),
        Question(id=str(uuid.uuid4()), text="How would you optimize this for better space complexity?", anchor_line=1, type="what_if")
    ]