import os
from fastapi import APIRouter, Cookie, Depends, Form, HTTPException, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.security import hash_password, sign_session, verify_password, verify_session
from app.models import User

router = APIRouter(tags=["auth"])
templates = Jinja2Templates(directory="app/templates")

ADMIN_EMAIL = os.getenv("SKILLFAST_ADMIN_EMAIL", "admin@skillfast.local")
ADMIN_PASSWORD = os.getenv("SKILLFAST_ADMIN_PASSWORD", "skillfast123")


def ensure_default_admin(db: Session) -> None:
    admin = db.query(User).filter(User.email == ADMIN_EMAIL).first()
    if not admin:
        db.add(
            User(
                name="Administrador SkillFast",
                email=ADMIN_EMAIL,
                role="admin",
                password_hash=hash_password(ADMIN_PASSWORD),
            )
        )
        db.commit()


def get_current_user(request: Request, skillfast_session: str | None = Cookie(default=None)):
    data = verify_session(skillfast_session)
    if not data:
        return None
    parts = data.split(":")
    if len(parts) != 3:
        return None
    return {"id": int(parts[0]), "email": parts[1], "role": parts[2]}


def require_admin(request: Request, skillfast_session: str | None = Cookie(default=None)):
    user = get_current_user(request, skillfast_session)
    if not user or user["role"] != "admin":
        raise HTTPException(status_code=307, headers={"Location": "/login?next=/admin"})
    return user


def require_facilitator_or_admin(request: Request, skillfast_session: str | None = Cookie(default=None)):
    user = get_current_user(request, skillfast_session)
    if not user or user["role"] not in ("admin", "facilitator"):
        raise HTTPException(status_code=307, headers={"Location": "/login?next=/facilitador/cursos"})
    return user


@router.get("/login", response_class=HTMLResponse)
def login_page(request: Request, next: str = "/", db: Session = Depends(get_db)):
    ensure_default_admin(db)
    return templates.TemplateResponse("login.html", {"request": request, "next": next, "error": None})


@router.post("/login")
def login_submit(
    request: Request,
    email: str = Form(...),
    password: str = Form(""),
    name: str = Form(""),
    role: str = Form("student"),
    next: str = Form("/"),
    db: Session = Depends(get_db),
):
    ensure_default_admin(db)
    clean_email = email.strip().lower()
    user = db.query(User).filter(User.email == clean_email).first()

    # Se for conta admin, exige palavra-passe válida
    if user and user.role == "admin":
        if not verify_password(password, user.password_hash):
            return templates.TemplateResponse(
                "login.html",
                {"request": request, "next": next, "error": "Credenciais de administrador inválidas."},
                status_code=401,
            )
    elif user and user.role == "facilitator":
        if not verify_password(password, user.password_hash):
            return templates.TemplateResponse(
                "login.html",
                {"request": request, "next": next, "error": "Credenciais de facilitador inválidas."},
                status_code=401,
            )
    else:
        # Fluxo prático: cria ou atualiza conta de aluno/facilitador
        if not user:
            user = User(
                name=(name.strip() or clean_email.split("@")[0]),
                email=clean_email,
                role=role if role in ("student", "facilitator") else "student",
                password_hash=hash_password(password or "acesso-rapido"),
            )
            db.add(user)
            db.commit()
            db.refresh(user)
        else:
            # Atualiza nome/role se fornecido
            if name.strip():
                user.name = name.strip()
            if role in ("student", "facilitator"):
                user.role = role
            db.commit()

    target = next if next.startswith("/") else "/"
    response = RedirectResponse(url=target, status_code=303)
    token = sign_session(f"{user.id}:{user.email}:{user.role}")
    response.set_cookie(
        key="skillfast_session",
        value=token,
        httponly=True,
        samesite="lax",
        max_age=60 * 60 * 24 * 7,
    )
    return response


@router.get("/logout")
def logout():
    response = RedirectResponse(url="/", status_code=303)
    response.delete_cookie("skillfast_session")
    return response
