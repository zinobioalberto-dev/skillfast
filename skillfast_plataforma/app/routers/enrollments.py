from fastapi import APIRouter, Depends, Form, HTTPException, Request
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session

from app.core.database import get_db

router = APIRouter(tags=["enrollments"])


@router.post("/inscrever/{course_id}")
def enroll_course(
    course_id: int,
    student_name: str = Form(...),
    student_email: str = Form(...),
    payment_method: str = Form(...),
    payment_reference: str = Form(""),
    db: Session = Depends(get_db),
):
    # Placeholder: registo de matrícula (pendente até confirmação/webhook)
    return RedirectResponse(url=f"/aluno/{course_id}?email={student_email}", status_code=303)


@router.post("/webhooks/payments/{provider}")
def payment_webhook(
    provider: str,
    request: Request,
    db: Session = Depends(get_db),
):
    # Placeholder: confirmação de pagamento via webhook
    return {"ok": True, "status": "pending"}
