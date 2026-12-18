from pathlib import Path

from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models import Course, Enrollment

router = APIRouter(tags=["materials"])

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


@router.get("/aluno/{slug}/livro")
def download_course_book(slug: str, email: str, db: Session = Depends(get_db)):
    """Compatibilidade: roteiro de livros do aluno matriculado (ver app/routers/learning.py)."""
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

    configured = COURSE_BOOKS.get(slug)
    candidates = []
    if configured:
        candidates.append(MATERIALS_DIR / configured)
        stem = Path(configured).stem
        candidates.append(MATERIALS_DIR / f"{stem}.pdf")
        candidates.append(MATERIALS_DIR / f"{stem}.md")

    file_path = next((c for c in candidates if c.exists() and c.is_file()), None)
    if not file_path:
        raise HTTPException(status_code=404, detail="Ficheiro do livro não encontrado em app/materials/.")

    media_type = "application/pdf" if file_path.suffix.lower() == ".pdf" else "text/markdown; charset=utf-8"
    return FileResponse(path=file_path, filename=file_path.name, media_type=media_type)
