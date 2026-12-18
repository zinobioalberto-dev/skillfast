import csv
import io
import json
from pathlib import Path
from typing import Optional

from fastapi import APIRouter, Depends, Form, HTTPException, Request
from fastapi.responses import HTMLResponse, RedirectResponse, StreamingResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models import Course, Enrollment, FacilitatorEvaluation, FacilitatorEvaluationSubmission, User
from app.routers.auth import require_admin, require_facilitator_or_admin

router = APIRouter(prefix="/facilitador", tags=["facilitator"])
templates = Jinja2Templates(directory="app/templates")

EVAL_GUIDES_DIR = Path("skillfast_plataforma/app/materials")


def load_evaluation_guide(course_slug: str) -> Optional[dict]:
    """Load evaluation guide from markdown file for a course."""
    # Try course-specific guide first
    guide_file = EVAL_GUIDES_DIR / f"99-guia-avaliacao-facilitador-{course_slug}.md"
    if not guide_file.exists():
        # Fallback to generic guide
        guide_file = EVAL_GUIDES_DIR / "99-guia-avaliacao-facilitador.md"
        if not guide_file.exists():
            return None

    content = guide_file.read_text(encoding="utf-8")

    # Parse sections
    sections = {
        "gate_criteria": "",
        "rubric": "",
        "proficiency_scale": "",
    }
    current_section = None
    for line in content.split("\n"):
        if "Critérios Eliminatórios" in line or "Gate Obrigatório" in line:
            current_section = "gate_criteria"
            continue
        elif "Rubrica de Avaliação" in line or "Rubrica" in line:
            current_section = "rubric"
            continue
        elif "Escala de Proficiência" in line or "Proficiência" in line:
            current_section = "proficiency_scale"
            continue
        elif line.startswith("# ") or line.startswith("## "):
            if current_section and current_section not in ["gate_criteria", "rubric", "proficiency_scale"]:
                current_section = None

        if current_section:
            sections[current_section] += line + "\n"

    return sections


def parse_rubric_to_json(rubric_md: str) -> list:
    """Parse markdown table rubric to list of dimensions."""
    dimensions = []
    in_table = False
    for line in rubric_md.split("\n"):
        if "| Dimensão" in line or "| Dimensao" in line:
            in_table = True
            continue
        if in_table and line.startswith("|") and "---" not in line:
            parts = [p.strip() for p in line.split("|")[1:-1]]
            if len(parts) >= 2:
                dimensions.append({"name": parts[0], "criteria": parts[1]})
        elif in_table and not line.startswith("|"):
            in_table = False
    return dimensions


def sanitize_dimension_name(name: str) -> str:
    """Sanitize dimension name for form field."""
    return name.replace(" ", "_").replace("/", "_").replace(".", "").replace(",", "")


@router.get("/cursos", response_class=HTMLResponse)
def facilitator_courses(request: Request, db: Session = Depends(get_db), user: dict = Depends(require_facilitator_or_admin)):
    """List courses with evaluation status for facilitator."""
    courses = db.query(Course).all()
    evaluations = {e.course_id: e for e in db.query(FacilitatorEvaluation).all()}

    course_data = []
    for course in courses:
        eval_obj = evaluations.get(course.id)
        submissions_count = db.query(FacilitatorEvaluationSubmission).filter(
            FacilitatorEvaluationSubmission.evaluation_id == eval_obj.id
        ).count() if eval_obj else 0
        course_data.append({
            "course": course,
            "has_evaluation": eval_obj is not None,
            "submissions_count": submissions_count,
        })

    return templates.TemplateResponse(
        "facilitator_courses.html",
        {"request": request, "courses": course_data, "user": user},
    )


@router.get("/cursos/{course_id}/avaliacao", response_class=HTMLResponse)
def facilitator_evaluation_form(request: Request, course_id: int, db: Session = Depends(get_db), user: dict = Depends(require_facilitator_or_admin)):
    """Show evaluation form for a course."""
    course = db.query(Course).filter(Course.id == course_id).first()
    if not course:
        raise HTTPException(status_code=404, detail="Curso não encontrado")

    evaluation = db.query(FacilitatorEvaluation).filter(FacilitatorEvaluation.course_id == course_id).first()

    if not evaluation:
        guide = load_evaluation_guide(course.slug)
        if guide:
            rubric_dims = parse_rubric_to_json(guide.get("rubric", ""))
        else:
            rubric_dims = []
            guide = {"gate_criteria": "", "rubric": "", "proficiency_scale": ""}
    else:
        rubric_dims = parse_rubric_to_json(evaluation.rubric)
        guide = {
            "gate_criteria": evaluation.gate_criteria,
            "rubric": evaluation.rubric,
            "proficiency_scale": evaluation.proficiency_scale,
        }

    enrollments = db.query(Enrollment).filter(
        Enrollment.course_id == course_id,
        Enrollment.status == "active"
    ).all()

    return templates.TemplateResponse(
        "facilitator_evaluation_form.html",
        {
            "request": request,
            "course": course,
            "evaluation": evaluation,
            "guide": guide,
            "rubric_dims": rubric_dims,
            "enrollments": enrollments,
            "user": user,
        },
    )


@router.post("/cursos/{course_id}/avaliacao/salvar")
def save_evaluation_config(
    course_id: int,
    gate_criteria: str = Form(...),
    rubric: str = Form(...),
    proficiency_scale: str = Form(...),
    db: Session = Depends(get_db),
    user: dict = Depends(require_facilitator_or_admin),
):
    """Save or update evaluation configuration for a course."""
    course = db.query(Course).filter(Course.id == course_id).first()
    if not course:
        raise HTTPException(status_code=404, detail="Curso não encontrado")

    evaluation = db.query(FacilitatorEvaluation).filter(FacilitatorEvaluation.course_id == course_id).first()
    if evaluation:
        evaluation.gate_criteria = gate_criteria
        evaluation.rubric = rubric
        evaluation.proficiency_scale = proficiency_scale
    else:
        evaluation = FacilitatorEvaluation(
            course_id=course_id,
            gate_criteria=gate_criteria,
            rubric=rubric,
            proficiency_scale=proficiency_scale,
        )
        db.add(evaluation)

    db.commit()
    return RedirectResponse(url=f"/facilitador/cursos/{course_id}/avaliacao", status_code=303)


@router.get("/cursos/{course_id}/avaliar/{enrollment_id}", response_class=HTMLResponse)
def evaluate_student(
    request: Request,
    course_id: int,
    enrollment_id: int,
    db: Session = Depends(get_db),
    user: dict = Depends(require_facilitator_or_admin),
):
    """Show form to evaluate a specific student."""
    course = db.query(Course).filter(Course.id == course_id).first()
    if not course:
        raise HTTPException(status_code=404, detail="Curso não encontrado")

    enrollment = db.query(Enrollment).filter(Enrollment.id == enrollment_id, Enrollment.course_id == course_id).first()
    if not enrollment:
        raise HTTPException(status_code=404, detail="Matrícula não encontrada")

    evaluation = db.query(FacilitatorEvaluation).filter(FacilitatorEvaluation.course_id == course_id).first()
    if not evaluation:
        raise HTTPException(status_code=400, detail="Configuração de avaliação não definida para este curso")

    existing = db.query(FacilitatorEvaluationSubmission).filter(
        FacilitatorEvaluationSubmission.evaluation_id == evaluation.id,
        FacilitatorEvaluationSubmission.student_email == enrollment.student_email
    ).first()

    rubric_dims = parse_rubric_to_json(evaluation.rubric)

    return templates.TemplateResponse(
        "facilitator_evaluate_student.html",
        {
            "request": request,
            "course": course,
            "enrollment": enrollment,
            "evaluation": evaluation,
            "rubric_dims": rubric_dims,
            "existing": existing,
            "user": user,
        },
    )


@router.post("/cursos/{course_id}/avaliar/{enrollment_id}")
async def submit_evaluation(
    request: Request,
    course_id: int,
    enrollment_id: int,
    db: Session = Depends(get_db),
    user: dict = Depends(require_facilitator_or_admin),
):
    """Submit evaluation for a student."""
    course = db.query(Course).filter(Course.id == course_id).first()
    if not course:
        raise HTTPException(status_code=404, detail="Curso não encontrado")

    enrollment = db.query(Enrollment).filter(Enrollment.id == enrollment_id, Enrollment.course_id == course_id).first()
    if not enrollment:
        raise HTTPException(status_code=404, detail="Matrícula não encontrada")

    evaluation = db.query(FacilitatorEvaluation).filter(FacilitatorEvaluation.course_id == course_id).first()
    if not evaluation:
        raise HTTPException(status_code=400, detail="Configuração de avaliação não definida")

    form_data = await request.form()

    # Parse rubric scores
    rubric_dims = parse_rubric_to_json(evaluation.rubric)
    rubric_scores = {}
    total = 0
    for dim in rubric_dims:
        field_name = f"score_{sanitize_dimension_name(dim['name'])}"
        score_str = form_data.get(field_name, "0")
        try:
            score = int(score_str)
        except ValueError:
            score = 0
        rubric_scores[dim['name']] = score
        total += score

    # Average the scores (each dimension weighted equally for simplicity)
    avg_score = round(total / len(rubric_dims)) if rubric_dims else 0

    gate_passed = form_data.get("gate_passed") == "true"
    facilitator_name = form_data.get("facilitator_name", user.get("name", ""))
    facilitator_email = form_data.get("facilitator_email", user.get("email", ""))
    proficiency_level = form_data.get("proficiency_level", "Em treino")
    process_adjustments = form_data.get("process_adjustments", "")
    notes = form_data.get("notes", "")

    # Check for existing submission
    existing = db.query(FacilitatorEvaluationSubmission).filter(
        FacilitatorEvaluationSubmission.evaluation_id == evaluation.id,
        FacilitatorEvaluationSubmission.student_email == enrollment.student_email
    ).first()

    if existing:
        existing.gate_passed = gate_passed
        existing.facilitator_name = facilitator_name
        existing.facilitator_email = facilitator_email
        existing.rubric_scores = json.dumps(rubric_scores, ensure_ascii=False)
        existing.total_score = avg_score
        existing.proficiency_level = proficiency_level
        existing.process_adjustments = process_adjustments
        existing.notes = notes
    else:
        submission = FacilitatorEvaluationSubmission(
            evaluation_id=evaluation.id,
            student_name=enrollment.student_name,
            student_email=enrollment.student_email,
            facilitator_name=facilitator_name,
            facilitator_email=facilitator_email,
            gate_passed=gate_passed,
            rubric_scores=json.dumps(rubric_scores, ensure_ascii=False),
            total_score=avg_score,
            proficiency_level=proficiency_level,
            process_adjustments=process_adjustments,
            notes=notes,
        )
        db.add(submission)

    db.commit()
    return RedirectResponse(url=f"/facilitador/cursos/{course_id}/avaliacao", status_code=303)


@router.get("/cursos/{course_id}/relatorio", response_class=HTMLResponse)
def evaluation_report(request: Request, course_id: int, db: Session = Depends(get_db), user: dict = Depends(require_facilitator_or_admin)):
    """Show evaluation report for a course."""
    course = db.query(Course).filter(Course.id == course_id).first()
    if not course:
        raise HTTPException(status_code=404, detail="Curso não encontrado")

    evaluation = db.query(FacilitatorEvaluation).filter(FacilitatorEvaluation.course_id == course_id).first()
    if not evaluation:
        raise HTTPException(status_code=400, detail="Configuração de avaliação não definida")

    submissions = db.query(FacilitatorEvaluationSubmission).filter(
        FacilitatorEvaluationSubmission.evaluation_id == evaluation.id
    ).all()

    total = len(submissions)
    autonomo = sum(1 for s in submissions if s.proficiency_level == "Autónomo")
    apto = sum(1 for s in submissions if s.proficiency_level == "Apto supervisionado")
    em_treino = sum(1 for s in submissions if s.proficiency_level == "Em treino")
    gate_passed = sum(1 for s in submissions if s.gate_passed)
    avg_score = round(sum(s.total_score for s in submissions) / total) if total > 0 else 0

    return templates.TemplateResponse(
        "facilitator_evaluation_report.html",
        {
            "request": request,
            "course": course,
            "evaluation": evaluation,
            "submissions": submissions,
            "stats": {
                "total": total,
                "autonomo": autonomo,
                "apto": apto,
                "em_treino": em_treino,
                "gate_passed": gate_passed,
                "avg_score": avg_score,
            },
            "user": user,
        },
    )


@router.get("/cursos/{course_id}/relatorio.csv")
def export_evaluation_csv(course_id: int, db: Session = Depends(get_db), user: dict = Depends(require_facilitator_or_admin)):
    """Export evaluation report as CSV."""
    course = db.query(Course).filter(Course.id == course_id).first()
    if not course:
        raise HTTPException(status_code=404, detail="Curso não encontrado")

    evaluation = db.query(FacilitatorEvaluation).filter(FacilitatorEvaluation.course_id == course_id).first()
    if not evaluation:
        raise HTTPException(status_code=400, detail="Configuração de avaliação não definida")

    submissions = db.query(FacilitatorEvaluationSubmission).filter(
        FacilitatorEvaluationSubmission.evaluation_id == evaluation.id
    ).all()

    buffer = io.StringIO()
    writer = csv.writer(buffer)
    writer.writerow([
        "aluno", "email_aluno", "facilitador", "email_facilitador",
        "data_avaliacao", "gate_aprovado", "pontuacao_total", "nivel_proficiencia",
        "ajuste_processo", "notas"
    ])

    for sub in submissions:
        writer.writerow([
            sub.student_name,
            sub.student_email,
            sub.facilitator_name,
            sub.facilitator_email,
            sub.created_at.strftime("%d/%m/%Y %H:%M"),
            "Sim" if sub.gate_passed else "Não",
            sub.total_score,
            sub.proficiency_level,
            sub.process_adjustments or "",
            sub.notes or "",
        ])

    buffer.seek(0)
    return StreamingResponse(
        iter([buffer.getvalue()]),
        media_type="text/csv",
        headers={"Content-Disposition": f"attachment; filename=avaliacao_{course.slug}.csv"},
    )