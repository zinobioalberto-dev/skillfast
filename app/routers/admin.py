import csv
import io
import uuid
from pathlib import Path

from fastapi import APIRouter, Depends, File, Form, HTTPException, Request, UploadFile
from fastapi.responses import HTMLResponse, RedirectResponse, StreamingResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models import Announcement, Course, Enrollment, Lesson, LessonCompletion, Module
from app.routers.auth import require_admin

router = APIRouter(prefix="/admin", tags=["admin"], dependencies=[Depends(require_admin)])
templates = Jinja2Templates(directory="app/templates")

MATERIALS_DIR = Path("app/materials")
ALLOWED_BOOK_EXTENSIONS = {".pdf", ".md"}


def course_progress_percent(db: Session, student_email: str, course_id: int) -> int:
    lessons = db.query(Lesson).join(Module).filter(Module.course_id == course_id).all()
    if not lessons:
        return 0
    lesson_ids = [l.id for l in lessons]
    done = (
        db.query(LessonCompletion)
        .filter(LessonCompletion.student_email == student_email, LessonCompletion.lesson_id.in_(lesson_ids))
        .count()
    )
    return round((done / len(lessons)) * 100)


@router.get("", response_class=HTMLResponse)
def admin_panel(request: Request, db: Session = Depends(get_db)):
    courses = db.query(Course).all()
    modules = db.query(Module).all()
    enrollments = db.query(Enrollment).order_by(Enrollment.created_at.desc()).all()

    rows = []
    percents = []
    pending_count = 0
    for enr in enrollments:
        if enr.status != "active":
            pending_count += 1
        pct = course_progress_percent(db, enr.student_email, enr.course_id)
        percents.append(pct)
        rows.append({"enrollment": enr, "course": enr.course, "percent": pct})

    avg_progress = round(sum(percents) / len(percents)) if percents else 0

    return templates.TemplateResponse(
        "admin.html",
        {
            "request": request,
            "courses": courses,
            "modules": modules,
            "rows": rows,
            "pending_count": pending_count,
            "avg_progress": avg_progress,
        },
    )


@router.post("/cursos")
def admin_create_course(
    title: str = Form(...),
    area: str = Form(...),
    duration_label: str = Form(...),
    workload_hours: int = Form(...),
    price_mzn: float = Form(...),
    summary: str = Form(...),
    syllabus: str = Form(...),
    preview_video_url: str = Form(""),
    db: Session = Depends(get_db),
):
    base_slug = "".join(c if c.isalnum() or c == " " else "" for c in title.lower()).strip().replace(" ", "-")[:95]
    slug = f"{base_slug or 'curso'}-{uuid.uuid4().hex[:4]}"
    course = Course(
        slug=slug,
        title=title.strip(),
        area=area.strip(),
        duration_label=duration_label.strip(),
        workload_hours=workload_hours,
        price_mzn=price_mzn,
        summary=summary.strip(),
        syllabus=syllabus.strip(),
        preview_video_url=preview_video_url.strip(),
    )
    db.add(course)
    db.commit()
    return RedirectResponse(url="/admin", status_code=303)


@router.post("/cursos/{course_id}/preco")
def admin_update_course_price(
    course_id: int,
    price_mzn: float = Form(...),
    db: Session = Depends(get_db),
):
    course = db.query(Course).filter(Course.id == course_id).first()
    if not course:
        raise HTTPException(status_code=404, detail="Curso não encontrado.")
    course.price_mzn = price_mzn
    db.commit()
    return RedirectResponse(url="/admin", status_code=303)


@router.post("/cursos/{course_id}/livro")
async def admin_upload_course_book(
    course_id: int,
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
):
    course = db.query(Course).filter(Course.id == course_id).first()
    if not course:
        raise HTTPException(status_code=404, detail="Curso não encontrado.")

    ext = Path(file.filename or "").suffix.lower()
    if ext not in ALLOWED_BOOK_EXTENSIONS:
        raise HTTPException(status_code=400, detail="Envie apenas ficheiros .pdf ou .md.")

    MATERIALS_DIR.mkdir(parents=True, exist_ok=True)
    slug_map = {
        "empreendedorismo-pratico": "empreendedorismo_pratico",
        "gestao-emocional-e-resiliencia": "gestao_emocional_resiliencia",
    }
    base = slug_map.get(course.slug, course.slug.replace("-", "_"))
    target_path = MATERIALS_DIR / f"{base}{ext}"
    content = await file.read()
    target_path.write_bytes(content)
    return RedirectResponse(url="/admin", status_code=303)


@router.post("/modulos")
def admin_create_module(
    course_id: int = Form(...),
    title: str = Form(...),
    order_index: int = Form(1),
    quiz_question: str = Form(...),
    quiz_options: str = Form(...),
    quiz_correct_index: int = Form(0),
    quiz_pass_score: int = Form(70),
    db: Session = Depends(get_db),
):
    course = db.query(Course).filter(Course.id == course_id).first()
    if not course:
        raise HTTPException(status_code=404, detail="Curso não encontrado.")

    module = Module(
        course_id=course_id,
        title=title.strip(),
        order_index=order_index,
        quiz_question=quiz_question.strip(),
        quiz_options=quiz_options.strip(),
        quiz_correct_index=quiz_correct_index,
        quiz_pass_score=quiz_pass_score,
    )
    db.add(module)
    db.commit()
    return RedirectResponse(url="/admin", status_code=303)


@router.post("/aulas")
def admin_create_lesson(
    module_id: int = Form(...),
    title: str = Form(...),
    video_provider: str = Form("external"),
    external_video_url: str = Form(...),
    practical_task: str = Form(...),
    order_index: int = Form(1),
    db: Session = Depends(get_db),
):
    module = db.query(Module).filter(Module.id == module_id).first()
    if not module:
        raise HTTPException(status_code=404, detail="Módulo não encontrado.")

    lesson = Lesson(
        module_id=module_id,
        title=title.strip(),
        video_provider=video_provider.strip(),
        external_video_url=external_video_url.strip(),
        practical_task=practical_task.strip(),
        order_index=order_index,
    )
    db.add(lesson)
    db.commit()
    return RedirectResponse(url="/admin", status_code=303)


@router.post("/matriculas/{enrollment_id}/ativar")
def admin_activate_enrollment(enrollment_id: int, db: Session = Depends(get_db)):
    enrollment = db.query(Enrollment).filter(Enrollment.id == enrollment_id).first()
    if enrollment:
        enrollment.status = "active"
        db.commit()
    return RedirectResponse(url="/admin", status_code=303)


@router.post("/avisos")
def admin_send_announcement(
    title: str = Form(...),
    message: str = Form(...),
    course_id: str = Form(""),
    db: Session = Depends(get_db),
):
    parsed_course_id = int(course_id) if course_id.isdigit() else None
    db.add(Announcement(title=title.strip(), message=message.strip(), course_id=parsed_course_id))
    db.commit()
    return RedirectResponse(url="/admin", status_code=303)


@router.get("/exportar-progresso.csv")
def export_progress_csv(db: Session = Depends(get_db)):
    enrollments = db.query(Enrollment).order_by(Enrollment.created_at.desc()).all()
    buffer = io.StringIO()
    writer = csv.writer(buffer)
    writer.writerow(["aluno", "email", "curso", "metodo_pagamento", "referencia", "estado", "progresso_pct"])

    for enr in enrollments:
        pct = course_progress_percent(db, enr.student_email, enr.course_id)
        writer.writerow(
            [
                enr.student_name,
                enr.student_email,
                enr.course.title if enr.course else enr.course_id,
                enr.payment_method,
                enr.payment_reference,
                enr.status,
                pct,
            ]
        )

    buffer.seek(0)
    return StreamingResponse(
        iter([buffer.getvalue()]),
        media_type="text/csv",
        headers={"Content-Disposition": "attachment; filename=skillfast_progresso.csv"},
    )
