from fastapi import APIRouter, Depends, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from app.core.database import get_db

router = APIRouter(tags=["catalog"])
templates = Jinja2Templates(directory="app/templates")


@router.get("/", response_class=HTMLResponse)
def catalog(request: Request, db: Session = Depends(get_db)):
    return templates.TemplateResponse("catalog.html", {"request": request})


@router.get("/cursos/{slug}", response_class=HTMLResponse)
def course_detail(slug: str, request: Request, db: Session = Depends(get_db)):
    return templates.TemplateResponse("course_detail.html", {"request": request, "slug": slug})
