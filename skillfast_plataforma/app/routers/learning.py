from fastapi import APIRouter, Depends, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from app.core.database import get_db

router = APIRouter(prefix="/aluno", tags=["learning"])
templates = Jinja2Templates(directory="app/templates")


@router.get("/{slug}", response_class=HTMLResponse)
def classroom(slug: str, request: Request, db: Session = Depends(get_db)):
    return templates.TemplateResponse("classroom.html", {"request": request, "slug": slug})


@router.post("/aulas/{lesson_id}/concluir")
def complete_lesson(lesson_id: int, request: Request, db: Session = Depends(get_db)):
    # Placeholder: marcação de conclusão de aula
    return HTMLResponse("Aula concluída (placeholder)")
