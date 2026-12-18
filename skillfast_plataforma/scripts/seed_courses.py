"""Seed inicial para a plataforma skillfast_plataforma.

Cria os cursos de exemplo e liga os materiais (.md) disponíveis em
app/materials/ aos cursos correspondentes. Se o banco já existir, apenas
adiciona cursos ainda inexistentes (idempotente).
"""

from app.core.database import Base, SessionLocal, engine
from app.models import Course, Lesson, Module

# Materiais disponíveis (livros .md em app/materials/)
MATERIALS = {
    "livro_1": "app/materials/livro_1_empreendedorismo_pratico.md",
    "livro_2": "app/materials/livro_2_gestao_emocional_resiliencia.md",
}


def _get_material_path(key: str) -> str:
    return MATERIALS.get(key, "")


def run_seed() -> None:
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        seed_data = [
            {
                "slug": "empreendedorismo-pratico",
                "title": "Empreendedorismo Prático",
                "area": "Negócios",
                "duration_label": "2 semanas",
                "workload_hours": 20,
                "price_mzn": 2500.0,
                "summary": "Validação de ideia, oferta, precificação e aquisição de clientes com foco em ação rápida.",
                "syllabus": "Ideia e validação; Oferta e preço; Aquisição de clientes; Rotina e crescimento.",
                "material_key": "livro_1",
                "modules": [
                    {
                        "title": "Módulo 1: Do Problema à Oferta",
                        "order_index": 1,
                        "lessons": [
                            {
                                "title": "Aula 1: Definir problema e público",
                                "video_provider": "external",
                                "external_video_url": "",
                                "practical_task": "Documente o problema, o público e uma hipótese de solução.",
                                "order_index": 1,
                            }
                        ],
                    }
                ],
            },
            {
                "slug": "gestao-emocional-resiliencia",
                "title": "Gestão Emocional e Resiliência",
                "area": "Pessoal",
                "duration_label": "1 semana",
                "workload_hours": 12,
                "price_mzn": 1800.0,
                "summary": "Autoconhecimento, regulação emocional e estratégias práticas de resiliência no trabalho.",
                "syllabus": "Autoconhecimento; Regulação emocional; Resiliência; Comunicação e bem-estar.",
                "material_key": "livro_2",
                "modules": [
                    {
                        "title": "Módulo 1: Entender Emoções",
                        "order_index": 1,
                        "lessons": [
                            {
                                "title": "Aula 1: Nomear emoções e gatilhos",
                                "video_provider": "external",
                                "external_video_url": "",
                                "practical_task": "Registe emoções e gatilhos durante um dia típico.",
                                "order_index": 1,
                            }
                        ],
                    }
                ],
            },
        ]

        for item in seed_data:
            if db.query(Course).filter(Course.slug == item["slug"]).first():
                continue

            course = Course(
                slug=item["slug"],
                title=item["title"],
                area=item["area"],
                duration_label=item["duration_label"],
                workload_hours=item["workload_hours"],
                price_mzn=item["price_mzn"],
                summary=item["summary"],
                syllabus=item["syllabus"],
            )

            for mod in item["modules"]:
                module = Module(
                    title=mod["title"],
                    order_index=mod["order_index"],
                )
                for les in mod["lessons"]:
                    lesson = Lesson(
                        title=les["title"],
                        video_provider=les["video_provider"],
                        external_video_url=les["external_video_url"],
                        practical_task=les["practical_task"],
                        order_index=les["order_index"],
                    )
                    module.lessons.append(lesson)
                course.modules.append(module)

            db.add(course)

        db.commit()
        print("Seed concluído para skillfast_plataforma.")
    finally:
        db.close()


if __name__ == "__main__":
    run_seed()
