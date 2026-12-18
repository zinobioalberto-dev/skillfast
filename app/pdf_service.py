from pathlib import Path
from datetime import datetime
import os
import sys
import secrets
from contextlib import contextmanager

from jinja2 import Template


@contextmanager
def _suppress_c_stderr():
    """Silencia warnings GLib-GIO (C-level) emitidos pelo WeasyPrint no Windows."""
    try:
        fd = sys.stderr.fileno()
        old = os.dup(fd)
        devnull = os.open(os.devnull, os.O_WRONLY)
        os.dup2(devnull, fd)
        os.close(devnull)
        try:
            yield
        finally:
            os.dup2(old, fd)
            os.close(old)
    except Exception:
        yield

CERT_DIR = Path("app/static/certificates")
CERT_DIR.mkdir(parents=True, exist_ok=True)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="pt">
<head>
  <meta charset="UTF-8" />
  <style>
    @page { size: A4 landscape; margin: 14mm; }
    body { font-family: "DejaVu Sans", Arial, sans-serif; margin: 0; padding: 0; color: #1f2937; }
    .certificate-border { border: 6px solid #1e3a8a; padding: 28px 36px; box-sizing: border-box; background: #ffffff; }
    .inner-line { border: 1.5px solid #93c5fd; padding: 24px 32px; box-sizing: border-box; display: flex; flex-direction: column; justify-content: space-between; min-height: 150mm; }
    .header { text-align: center; }
    .school-name { font-size: 13px; font-weight: bold; letter-spacing: 2px; text-transform: uppercase; color: #1e40af; margin-bottom: 6px; }
    .title { font-size: 32px; font-weight: bold; color: #111827; margin: 4px 0 12px 0; }
    .subtitle { font-size: 14px; color: #4b5563; }
    .recipient-block { text-align: center; margin: 14px 0; }
    .student-name { font-size: 28px; font-weight: bold; color: #1e3a8a; border-bottom: 2px solid #cbd5e1; display: inline-block; padding: 4px 24px 8px 24px; margin: 8px 0 12px 0; }
    .course-text { font-size: 15px; line-height: 1.6; max-width: 720px; margin: 0 auto; color: #374151; }
    .footer { display: flex; justify-content: space-between; align-items: flex-end; border-top: 1px solid #e5e7eb; padding-top: 14px; font-size: 11px; color: #4b5563; }
    .code-box strong { color: #111827; font-size: 12px; }
    .validation-url { color: #1e40af; margin-top: 3px; }
  </style>
</head>
<body>
  <div class="certificate-border">
    <div class="inner-line">
      <div class="header">
        <div class="school-name">{{ school_name }}</div>
        <div class="title">CERTIFICADO DE CONCLUSÃO</div>
        <div class="subtitle">Certificamos que</div>
      </div>

      <div class="recipient-block">
        <div class="student-name">{{ student_name }}</div>
        <p class="course-text">
          concluiu com aproveitamento ({{ score }}%) o módulo <strong>{{ module_title }}</strong>
          do curso <strong>{{ course_title }}</strong>, com carga horária de referência de
          <strong>{{ workload_hours }} horas</strong>, em <strong>{{ issue_date }}</strong>.
        </p>
      </div>

      <div class="footer">
        <div>
          <div><strong>Direção Académica</strong></div>
          <div>{{ school_name }}</div>
        </div>
        <div class="code-box" style="text-align: right;">
          <div>Código de validação: <strong>{{ certificate_code }}</strong></div>
          <div class="validation-url">Validar em: {{ validation_url }}</div>
        </div>
      </div>
    </div>
  </div>
</body>
</html>
"""


def generate_certificate_code(year: int | None = None) -> str:
    yr = year or datetime.now().year
    token = secrets.token_hex(4).upper()
    return f"CERT-{yr}-{token}"


def generate_certificate_pdf(
    code: str,
    student_name: str,
    course_title: str,
    module_title: str,
    workload_hours: int,
    score: int,
    issued_date_str: str,
    school_name: str = "SkillFast — Escola de Cursos Práticos",
    base_validation_url: str = "http://127.0.0.1:8001/validar",
) -> str:
    """Gera PDF do certificado e retorna o URL estático (/static/certificates/...)."""
    filename = f"{code}.pdf"
    pdf_path = CERT_DIR / filename
    validation_url = f"{base_validation_url.rstrip('/')}/{code}"

    rendered_html = Template(HTML_TEMPLATE).render(
        school_name=school_name,
        student_name=student_name,
        course_title=course_title,
        module_title=module_title,
        workload_hours=workload_hours,
        score=score,
        issue_date=issued_date_str,
        certificate_code=code,
        validation_url=validation_url,
    )

    try:
        from weasyprint import HTML
        with _suppress_c_stderr():
            HTML(string=rendered_html).write_pdf(str(pdf_path))
    except Exception:
        # Fallback para ReportLab caso WeasyPrint não esteja disponível
        from reportlab.lib.pagesizes import A4, landscape
        from reportlab.pdfgen import canvas

        c = canvas.Canvas(str(pdf_path), pagesize=landscape(A4))
        width, height = landscape(A4)
        c.setLineWidth(3)
        c.rect(28, 28, width - 56, height - 56)
        c.setFont("Helvetica-Bold", 26)
        c.drawCentredString(width / 2, height - 95, "SKILLFAST — CERTIFICADO DE CONCLUSÃO")
        c.setFont("Helvetica", 12)
        c.drawCentredString(width / 2, height - 125, "Formação Livre Prática (70% Prático / 30% Teórico)")
        c.setFont("Helvetica", 15)
        c.drawCentredString(width / 2, height - 180, "Certificamos que")
        c.setFont("Helvetica-Bold", 24)
        c.drawCentredString(width / 2, height - 215, student_name)
        c.setFont("Helvetica", 14)
        c.drawCentredString(width / 2, height - 255, f"concluiu com aprovação ({score}%) o {module_title} do curso:")
        c.setFont("Helvetica-Bold", 18)
        c.drawCentredString(width / 2, height - 288, course_title)
        c.setFont("Helvetica", 12)
        c.drawCentredString(width / 2, height - 325, f"Carga horária de referência: {workload_hours}h  |  Data de emissão: {issued_date_str}")
        c.setFont("Helvetica-Bold", 11)
        c.drawCentredString(width / 2, 72, f"Código Único de Validação: {code}")
        c.setFont("Helvetica", 10)
        c.drawCentredString(width / 2, 54, "Certificado de conclusão de formação livre emitido pela SkillFast (não equivale a diploma universitário).")
        c.showPage()
        c.save()

    return f"/static/certificates/{filename}"