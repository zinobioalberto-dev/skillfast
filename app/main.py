import uuid
from datetime import datetime
from fastapi import Depends, FastAPI, Form, HTTPException, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from app.core.database import Base, engine, get_db
from app.models import (
    Announcement,
    Certificate,
    Course,
    Enrollment,
    FacilitatorEvaluation,
    FacilitatorEvaluationSubmission,
    Lesson,
    LessonCompletion,
    Module,
)
from app.pdf_service import generate_certificate_pdf
from app.routers import admin, auth, enrollments, facilitator, learning

Base.metadata.create_all(bind=engine)

app = FastAPI(title="SkillFast — Escola de Cursos Práticos")
app.mount("/static", StaticFiles(directory="app/static"), name="static")
templates = Jinja2Templates(directory="app/templates")

app.include_router(auth.router)
app.include_router(enrollments.router)
app.include_router(learning.router)
app.include_router(admin.router)
app.include_router(facilitator.router)


# --- 1. VITRINE E INSCRIÇÃO (M-Pesa, e-Mola, Cartão) ---
@app.get("/", response_class=HTMLResponse)
def catalog_page(request: Request, db: Session = Depends(get_db)):
    courses = db.query(Course).order_by(Course.id.asc()).all()
    announcements = (
        db.query(Announcement)
        .order_by(Announcement.created_at.desc())
        .limit(5)
        .all()
    )
    return templates.TemplateResponse(
        "catalog.html",
        {"request": request, "courses": courses, "announcements": announcements},
    )


@app.get("/cursos/{slug}", response_class=HTMLResponse)
def course_detail(slug: str, request: Request, db: Session = Depends(get_db)):
    course = db.query(Course).filter(Course.slug == slug).first()
    if not course:
        raise HTTPException(status_code=404, detail="Curso não encontrado")
    return templates.TemplateResponse("course_detail.html", {"request": request, "course": course})


# --- 2. ÁREA DO ALUNO E PROGRESSO E 3. AVALIAÇÃO/ CERTIFICADO ---
# (as rotas de aprendizagem estão em app/routers/learning.py: /aluno/{slug},
#  /aluno/{slug}/livro, /aulas/{id}/concluir e /modulos/{id}/avaliar)


@app.get("/validar/{code}", response_class=HTMLResponse)
def validate_certificate(code: str, request: Request, db: Session = Depends(get_db)):
    cert = db.query(Certificate).filter(Certificate.code == code).first()
    course = db.query(Course).filter(Course.id == cert.course_id).first() if cert else None
    return templates.TemplateResponse(
        "certificate_validate.html",
        {"request": request, "code": code, "cert": cert, "course": course},
    )
