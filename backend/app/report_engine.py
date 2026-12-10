import io
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer,
                                Table, TableStyle)
from reportlab.lib import colors

def build_pdf(student_name: str, metrics: dict, scorecard: dict,
              transcript: list) -> bytes:
    buf = io.BytesIO()
    doc = SimpleDocTemplate(buf, pagesize=A4,
                            leftMargin=2*cm, rightMargin=2*cm,
                            topMargin=2*cm, bottomMargin=2*cm)
    styles = getSampleStyleSheet()
    story = []

    story.append(Paragraph("<b>VivaPilot — Oral Viva Diagnostic Report</b>", styles["Title"]))
    story.append(Spacer(1, 12))
    story.append(Paragraph(f"<b>Student:</b> {student_name}", styles["Normal"]))
    story.append(Paragraph(f"<b>Language:</b> Python", styles["Normal"]))
    story.append(Spacer(1, 16))

    story.append(Paragraph("<b>Code Metrics</b>", styles["Heading2"]))
    metric_data = [
        ["Metric", "Value"],
        ["Cyclomatic Complexity", str(metrics["cyclomatic_complexity"])],
        ["Max Loop Depth", str(metrics["max_loop_depth"])],
        ["Recursion", str(metrics["has_recursion"])],
        ["Lines of Code", str(metrics["line_count"])],
    ]
    t = Table(metric_data, colWidths=[8*cm, 6*cm])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1e40af")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("FONTSIZE", (0, 0), (-1, -1), 9),
    ]))
    story.append(t)
    story.append(Spacer(1, 16))

    story.append(Paragraph("<b>Scorecard</b>", styles["Heading2"]))
    score_data = [
        ["Dimension", "Score (0-10)"],
        ["Logic", str(scorecard["logic_score"])],
        ["Conceptual Depth", str(scorecard["depth_score"])],
        ["Articulation", str(scorecard["articulation_score"])],
        ["AI-Plagiarism Risk", scorecard["plagiarism_risk"].upper()],
    ]
    t2 = Table(score_data, colWidths=[8*cm, 6*cm])
    t2.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1e40af")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("FONTSIZE", (0, 0), (-1, -1), 9),
    ]))
    story.append(t2)
    story.append(Spacer(1, 16))

    story.append(Paragraph("<b>Viva Transcript</b>", styles["Heading2"]))
    for entry in transcript:
        role = "Examiner" if entry["role"] == "examiner" else "Student"
        color = "#1e40af" if role == "Examiner" else "#047857"
        story.append(Paragraph(
            f'<font color="{color}"><b>{role}:</b></font> {entry["text"]}',
            styles["Normal"]))
        story.append(Spacer(1, 4))

    doc.build(story)
    return buf.getvalue()