"""
ATS-safe CV PDF builder.

Design principles (do not deviate — this is what keeps it parseable by
applicant tracking systems):
- Single column, top-to-bottom reading order only.
- Standard base-14 font (Helvetica family) — no custom/embedded fonts.
- No tables, text boxes, multi-column layouts, images, or icons.
- Plain section headers as real text (not images), consistent order.
- Bullets as plain "-" characters, not custom bullet glyphs/symbols.
- Contact info as plain text, not in a header/footer object.

Usage:
    from cv_template import build_cv_pdf
    build_cv_pdf(data, "output.pdf")

`data` schema:
{
  "name": str,
  "title": str,
  "location": str, "phone": str, "email": str,
  "summary": str,
  "experience": [
      {"role": str, "company": str, "dates": str, "bullets": [str, ...]},
      ...
  ],
  "skills": [ {"category": str, "items": str}, ... ],
  "certifications": [str, ...],
  "languages": [str, ...],
  "labels": {  # section header text, for localization
      "summary": "PROFESSIONAL SUMMARY",
      "experience": "PROFESSIONAL EXPERIENCE",
      "skills": "TECHNICAL SKILLS",
      "certifications": "CERTIFICATIONS & EDUCATION",
      "languages": "LANGUAGES",
  }
}
"""

from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, HRFlowable
)
from reportlab.lib import colors

DARK = colors.HexColor("#1a1a1a")
ACCENT = colors.HexColor("#333333")
RULE = colors.HexColor("#999999")

DEFAULT_LABELS = {
    "summary": "PROFESSIONAL SUMMARY",
    "experience": "PROFESSIONAL EXPERIENCE",
    "skills": "TECHNICAL SKILLS",
    "certifications": "CERTIFICATIONS & EDUCATION",
    "languages": "LANGUAGES",
}


def _styles():
    return {
        "name": ParagraphStyle(
            "name", fontName="Helvetica-Bold", fontSize=20, leading=24,
            textColor=DARK, spaceAfter=2, alignment=TA_LEFT,
        ),
        "title": ParagraphStyle(
            "title", fontName="Helvetica", fontSize=11, leading=14,
            textColor=ACCENT, spaceAfter=4, alignment=TA_LEFT,
        ),
        "contact": ParagraphStyle(
            "contact", fontName="Helvetica", fontSize=9.5, leading=13,
            textColor=ACCENT, spaceAfter=10, alignment=TA_LEFT,
        ),
        "section": ParagraphStyle(
            "section", fontName="Helvetica-Bold", fontSize=11.5, leading=14,
            textColor=DARK, spaceBefore=12, spaceAfter=4,
            alignment=TA_LEFT,
        ),
        "body": ParagraphStyle(
            "body", fontName="Helvetica", fontSize=10, leading=14,
            textColor=DARK, spaceAfter=6, alignment=TA_LEFT,
        ),
        "role": ParagraphStyle(
            "role", fontName="Helvetica-Bold", fontSize=10.5, leading=13,
            textColor=DARK, spaceBefore=6, spaceAfter=0,
        ),
        "role_meta": ParagraphStyle(
            "role_meta", fontName="Helvetica-Oblique", fontSize=9.5,
            leading=12, textColor=ACCENT, spaceAfter=4,
        ),
        "bullet": ParagraphStyle(
            "bullet", fontName="Helvetica", fontSize=10, leading=13.5,
            textColor=DARK, leftIndent=12, spaceAfter=2,
        ),
    }


def _section_header(text, styles):
    return [
        Paragraph(text, styles["section"]),
        HRFlowable(width="100%", thickness=0.75, color=RULE, spaceAfter=6),
    ]


def build_cv_pdf(data: dict, output_path: str):
    labels = {**DEFAULT_LABELS, **data.get("labels", {})}
    styles = _styles()
    story = []

    # Header
    story.append(Paragraph(data["name"], styles["name"]))
    story.append(Paragraph(data["title"], styles["title"]))
    contact_line = "  |  ".join(
        filter(None, [data.get("location"), data.get("phone"), data.get("email")])
    )
    story.append(Paragraph(contact_line, styles["contact"]))

    # Summary
    if data.get("summary"):
        story += _section_header(labels["summary"], styles)
        story.append(Paragraph(data["summary"], styles["body"]))

    # Experience
    if data.get("experience"):
        story += _section_header(labels["experience"], styles)
        for job in data["experience"]:
            role_line = job["role"]
            story.append(Paragraph(role_line, styles["role"]))
            meta_line = f'{job["company"]} | {job["dates"]}'
            story.append(Paragraph(meta_line, styles["role_meta"]))
            for b in job.get("bullets", []):
                story.append(Paragraph(f"- {b}", styles["bullet"]))

    # Skills
    if data.get("skills"):
        story += _section_header(labels["skills"], styles)
        for cat in data["skills"]:
            line = f'<b>{cat["category"]}:</b> {cat["items"]}'
            story.append(Paragraph(line, styles["body"]))

    # Certifications & Education
    if data.get("certifications"):
        story += _section_header(labels["certifications"], styles)
        for c in data["certifications"]:
            story.append(Paragraph(f"- {c}", styles["bullet"]))

    # Languages
    if data.get("languages"):
        story += _section_header(labels["languages"], styles)
        story.append(Paragraph(" | ".join(data["languages"]), styles["body"]))

    doc = SimpleDocTemplate(
        output_path, pagesize=letter,
        leftMargin=0.75 * inch, rightMargin=0.75 * inch,
        topMargin=0.6 * inch, bottomMargin=0.6 * inch,
        title=data.get("name", "CV"),
    )
    doc.build(story)
