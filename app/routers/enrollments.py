import os
from fastapi import APIRouter, Depends, Form, Header, HTTPException, Request
from fastapi.responses import RedirectResponse
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models import Course, Enrollment

router = APIRouter(tags=["enrollments"])
WEBHOOK_SECRET = os.getenv("SKILLFAST_WEBHOOK_SECRET", "troque-este-token-webhook")


class PaymentWebhookPayload(BaseModel):
    student_email: str
    course_slug: str
    payment_reference: str
    status: str = "confirmed"  # confirmed | failed


@router.post("/inscrever/{course_id}")
def enroll_course(
    course_id: int,
    student_name: str = Form(...),
    student_email: str = Form(...),
    payment_method: str = Form(...),
    payment_reference: str = Form(""),
    db: Session = Depends(get_db),
):
    course = db.query(Course).filter(Course.id == course_id).first()
    if not course:
        raise HTTPException(status_code=404, detail="Curso não encontrado")

    clean_email = student_email.strip().lower()
    clean_ref = payment_reference.strip()

    # Evita reutilizar a mesma referência de pagamento noutra matrícula
    if clean_ref:
        existing_ref = (
            db.query(Enrollment)
            .filter(Enrollment.payment_reference == clean_ref, Enrollment.student_email != clean_email)
            .first()
        )
        if existing_ref:
            raise HTTPException(status_code=409, detail="Referência de pagamento já utilizada.")

    enrollment = (
        db.query(Enrollment)
        .filter(Enrollment.student_email == clean_email, Enrollment.course_id == course_id)
        .first()
    )
    if enrollment:
        enrollment.student_name = student_name.strip()
        enrollment.payment_method = payment_method
        if clean_ref:
            enrollment.payment_reference = clean_ref
        if enrollment.status != "active":
            enrollment.status = "pending"
    else:
        enrollment = Enrollment(
            student_name=student_name.strip(),
            student_email=clean_email,
            payment_method=payment_method,
            payment_reference=clean_ref,
            status="pending",
            course_id=course_id,
        )
        db.add(enrollment)

    db.commit()
    return RedirectResponse(
        url=f"/aluno/{course.slug}?email={clean_email}",
        status_code=303,
    )


@router.post("/webhooks/payments/{provider}")
def payment_webhook(
    provider: str,
    payload: PaymentWebhookPayload,
    request: Request,
    x_webhook_token: str | None = Header(default=None),
    db: Session = Depends(get_db),
):
    if provider not in {"mpesa", "emola", "card"}:
        raise HTTPException(status_code=400, detail="Provedor de pagamento não suportado.")

    if not x_webhook_token or x_webhook_token != WEBHOOK_SECRET:
        raise HTTPException(status_code=401, detail="Assinatura/token de webhook inválido.")

    course = db.query(Course).filter(Course.slug == payload.course_slug).first()
    if not course:
        raise HTTPException(status_code=404, detail="Curso não encontrado.")

    clean_email = payload.student_email.strip().lower()
    enrollment = (
        db.query(Enrollment)
        .filter(Enrollment.student_email == clean_email, Enrollment.course_id == course.id)
        .first()
    )
    if not enrollment:
        raise HTTPException(status_code=404, detail="Matrícula não encontrada para confirmação.")

    if payload.status == "confirmed":
        enrollment.payment_method = provider
        enrollment.payment_reference = payload.payment_reference
        enrollment.status = "active"
        db.commit()
        return {"ok": True, "status": "active", "reference": payload.payment_reference}

    enrollment.status = "pending"
    db.commit()
    return {"ok": True, "status": "pending", "reference": payload.payment_reference}
