from fastapi import APIRouter, Depends, Form, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from app.core.database import get_db

router = APIRouter(prefix="/admin", tags=["admin"])
templates = Jinja2Templates(directory="app/templates")


@router.get("", response_class=HTMLResponse)
def admin_panel(request: Request, db: Session = Depends(get_db)):
    return templates.TemplateResponse("admin.html", {"request": request})


@router.post("/cursos")
def admin_create_course(
    title: str = Form(...),
    area: str = Form(...),
    duration_label: str = Form(...),
    workload_hours: int = Form(...),
    price_mzn: float = Form(...),
    summary: str = Form(...),
    syllabus: str = Form(...),
    db: Session = Depends(get_db),
):
    # Placeholder: implementação de cadastro de curso
    return RedirectResponse(url="/admin", status_code=303)
