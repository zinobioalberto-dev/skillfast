import uuid
from datetime import datetime
from pathlib import Path

from fastapi import APIRouter, Depends, Form, HTTPException, Request
from fastapi.responses import FileResponse, HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models import (
    Announcement,
    Certificate,
    Course,
    Enrollment,
    Lesson,
    LessonCompletion,
    Module,
)
from app.pdf_service import generate_certificate_pdf

router = APIRouter(tags=["learning"])
templates = Jinja2Templates(directory="app/templates")

MATERIALS_DIR = Path("app/materials")
COURSE_BOOKS = {
    "confeitaria-bolos-e-doces": "confeitaria_bolos_e_doces_manual.md",
    "pacote-office-produtividade": "pacote_office_manual.md",
    "maquiagem-profissional-pratica": "maquiagem_profissional_manual.md",
    "manutencao-de-motos": "manutencao_de_motos_manual.md",
    "marketing-digital-basico": "marketing_digital_manual.md",
    "empreendedorismo-pratico": "empreendedorismo_pratico_manual.md",
    "gestao-emocional-e-resiliencia": "gestao_emocional_resiliencia_manual.md",
}


def calculate_progress(db: Session, student_email: str, course_id: int) -> dict:
    lessons = (
        db.query(Lesson)
        .join(Module)
        .filter(Module.course_id == course_id)
        .all()
    )
    total = len(lessons)
    if total == 0:
        return {"completed": 0, "total": 0, "percent": 0, "completed_ids": set()}

    lesson_ids = [lesson.id for lesson in lessons]
    completions = (
        db.query(LessonCompletion)
        .filter(
            LessonCompletion.student_email == student_email,
            LessonCompletion.lesson_id.in_(lesson_ids),
        )
        .all()
    )
    completed_ids = {item.lesson_id for item in completions}
    percent = round((len(completed_ids) / total) * 100)
    return {
        "completed": len(completed_ids),
        "total": total,
        "percent": percent,
        "completed_ids": completed_ids,
    }


def _resolve_book_file(slug: str) -> Path:
    MATERIALS_DIR.mkdir(parents=True, exist_ok=True)
    configured_name = COURSE_BOOKS.get(slug)
    candidates = []
    if configured_name:
        candidates.append(MATERIALS_DIR / configured_name)
        stem = Path(configured_name).stem
        candidates.append(MATERIALS_DIR / f"{stem}.pdf")
        candidates.append(MATERIALS_DIR / f"{stem}.md")

    for candidate in candidates:
        if candidate.exists() and candidate.is_file():
            return candidate
    raise HTTPException(status_code=404, detail="Livro não encontrado para este curso.")


@router.get("/aluno/{slug}", response_class=HTMLResponse)
def student_classroom(slug: str, email: str, request: Request, db: Session = Depends(get_db)):
    course = db.query(Course).filter(Course.slug == slug).first()
    if not course:
        raise HTTPException(status_code=404, detail="Curso não encontrado")

    enrollment = (
        db.query(Enrollment)
        .filter(Enrollment.course_id == course.id, Enrollment.student_email == email)
        .first()
    )
    progress = calculate_progress(db, email, course.id)
    certificates = (
        db.query(Certificate)
        .filter(Certificate.course_id == course.id, Certificate.student_email == email)
        .all()
    )
    announcements = (
        db.query(Announcement)
        .filter((Announcement.course_id == course.id) | (Announcement.course_id.is_(None)))
        .order_by(Announcement.created_at.desc())
        .all()
    )

    has_book = False
    if enrollment and enrollment.status == "active":
        try:
            _resolve_book_file(slug)
            has_book = True
        except HTTPException:
            has_book = False

    return templates.TemplateResponse(
        "classroom.html",
        {
            "request": request,
            "course": course,
            "email": email,
            "enrollment": enrollment,
            "progress": progress,
            "certificates": certificates,
            "announcements": announcements,
            "has_book": has_book,
        },
    )


@router.get("/aluno/{slug}/livro")
def download_course_book(slug: str, email: str, db: Session = Depends(get_db)):
    course = db.query(Course).filter(Course.slug == slug).first()
    if not course:
        raise HTTPException(status_code=404, detail="Curso não encontrado")

    enrollment = (
        db.query(Enrollment)
        .filter(
            Enrollment.course_id == course.id,
            Enrollment.student_email == email,
            Enrollment.status == "active",
        )
        .first()
    )
    if not enrollment:
        raise HTTPException(
            status_code=403,
            detail="Acesso ao livro liberado apenas para matrículas ativas.",
        )

    file_path = _resolve_book_file(slug)
    media_type = (
        "application/pdf"
        if file_path.suffix.lower() == ".pdf"
        else "text/markdown; charset=utf-8"
    )
    return FileResponse(path=file_path, filename=file_path.name, media_type=media_type)


@router.post("/aulas/{lesson_id}/concluir")
def complete_lesson(
    lesson_id: int,
    student_email: str = Form(...),
    slug: str = Form(...),
    db: Session = Depends(get_db),
):
    lesson = db.query(Lesson).filter(Lesson.id == lesson_id).first()
    if not lesson:
        raise HTTPException(status_code=404, detail="Aula não encontrada")

    exists = (
        db.query(LessonCompletion)
        .filter(LessonCompletion.student_email == student_email, LessonCompletion.lesson_id == lesson_id)
        .first()
    )
    if not exists:
        db.add(LessonCompletion(student_email=student_email, lesson_id=lesson_id))
        db.commit()

    return RedirectResponse(url=f"/aluno/{slug}?email={student_email}", status_code=303)


@router.post("/modulos/{module_id}/avaliar")
def submit_module_quiz(
    module_id: int,
    student_name: str = Form(...),
    student_email: str = Form(...),
    selected_option: int = Form(...),
    slug: str = Form(...),
    db: Session = Depends(get_db),
):
    module = db.query(Module).filter(Module.id == module_id).first()
    if not module:
        raise HTTPException(status_code=404, detail="Módulo não encontrado")

    course = module.course
    score = 100 if selected_option == module.quiz_correct_index else 40

    if score >= module.quiz_pass_score:
        code = f"SKF-{datetime.utcnow().year}-{uuid.uuid4().hex[:6].upper()}"
        issued_date = datetime.utcnow().strftime("%d/%m/%Y")
        pdf_url = generate_certificate_pdf(
            code=code,
            student_name=student_name,
            course_title=course.title,
            module_title=module.title,
            workload_hours=course.workload_hours,
            score=score,
            issued_date_str=issued_date,
        )
        cert = Certificate(
            code=code,
            student_name=student_name,
            student_email=student_email,
            course_id=course.id,
            module_id=module.id,
            score=score,
            pdf_path=pdf_url,
        )
        db.add(cert)
        db.commit()

    return RedirectResponse(url=f"/aluno/{slug}?email={student_email}", status_code=303)
