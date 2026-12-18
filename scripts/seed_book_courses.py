import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.core.database import Base, SessionLocal, engine
from app.models import Course, Lesson, Module

BOOK_COURSES_SEED = [
    {
        "slug": "empreendedorismo-pratico",
        "title": "Empreendedorismo Prático",
        "area": "Empreendedorismo e Negócios",
        "duration_label": "10 semanas",
        "workload_hours": 15,
        "practical_ratio": "70% prático / 30% teórico",
        "price_mzn": 0.0,
        "summary": (
            "Guia prático em 10 encontros para iniciar, precificar, vender, controlar o "
            "caixa e fazer crescer um pequeno negócio ou atividade de geração de renda."
        ),
        "syllabus": (
            "1. Propósito, diagnóstico e diário de bordo; "
            "2. Necessidades do cliente e oportunidade de mercado; "
            "3. Custos, margem e precificação; "
            "4. Cliente-alvo, proposta de valor e primeira venda; "
            "5. Atendimento, retenção e melhoria contínua; "
            "6. Registros financeiros e resultado (lucro ou prejuízo); "
            "7. Separação de finanças e limites financeiros; "
            "8. Fluxo de caixa, sazonalidade e reserva; "
            "9. Crescimento e hábitos de gestão; "
            "10. Fontes de recursos, ética e plano de 90 dias."
        ),
        "preview_video_url": "",
        "modules": [
            {
                "title": "Módulo 1: Base, Mercado, Preço e Primeira Venda (Aulas 1 a 4)",
                "order_index": 1,
                "quiz_question": (
                    "Ao calcular o preço de um produto ou serviço para evitar prejuízo "
                    "escondido, o que deve entrar na conta além do material direto?"
                ),
                "quiz_options": (
                    "Custos variáveis, parcela dos custos fixos, valor do próprio tempo e margem||"
                    "Apenas o valor pago no insumo mais barato da semana||"
                    "O preço que o concorrente pratica sem conferir os próprios custos"
                ),
                "quiz_correct_index": 0,
                "quiz_pass_score": 70,
                "lessons": [
                    {
                        "title": "Aula 1: Propósito, diagnóstico e diário de bordo",
                        "video_provider": "external",
                        "external_video_url": "",
                        "practical_task": (
                            "Preencher o Diagnóstico Inicial (situação atual, meta de 6 meses, "
                            "tempo disponível por semana e 3 habilidades), criar o Diário de Bordo "
                            "e anotar 3 problemas ou reclamações observados na semana."
                        ),
                        "order_index": 1,
                    },
                    {
                        "title": "Aula 2: Necessidades do cliente e oportunidade de mercado",
                        "video_provider": "external",
                        "external_video_url": "",
                        "practical_task": (
                            "Preencher o Mapa de problemas e diferenciais com 2 problemas reais, "
                            "conversar com pelo menos 3 pessoas do público-alvo e registrar o "
                            "aprendizado mais útil no diário de bordo."
                        ),
                        "order_index": 2,
                    },
                    {
                        "title": "Aula 3: Custos, margem e precificação",
                        "video_provider": "external",
                        "external_video_url": "",
                        "practical_task": (
                            "Fazer a Conta real do item para 1 produto ou serviço (insumos, "
                            "custo variável, parcela de custos fixos, valor do próprio tempo e "
                            "margem), calcular o preço de pelo menos 2 itens e listar os gastos fixos mensais."
                        ),
                        "order_index": 3,
                    },
                    {
                        "title": "Aula 4: Cliente-alvo, proposta de valor e primeira venda",
                        "video_provider": "external",
                        "external_video_url": "",
                        "practical_task": (
                            "Escrever Minha oferta em 4 linhas, apresentar a oferta para pelo menos "
                            "5 pessoas do público-alvo e registrar contatos, dúvidas/objeções e "
                            "vendas ou orçamentos no diário de bordo."
                        ),
                        "order_index": 4,
                    },
                ],
            },
            {
                "title": "Módulo 2: Atendimento, Finanças e Limites (Aulas 5 a 7)",
                "order_index": 2,
                "quiz_question": (
                    "Qual é uma das causas mais comuns de aperto financeiro em pequenos negócios?"
                ),
                "quiz_options": (
                    "Misturar dinheiro do negócio com dinheiro pessoal e operar sem registros||"
                    "Anotar entradas e saídas diariamente e definir retirada consciente||"
                    "Ouvir o feedback dos clientes para melhorar a entrega"
                ),
                "quiz_correct_index": 0,
                "quiz_pass_score": 70,
                "lessons": [
                    {
                        "title": "Aula 5: Atendimento, retenção e melhoria contínua",
                        "video_provider": "external",
                        "external_video_url": "",
                        "practical_task": (
                            "Preencher o Termômetro de experiência e melhoria, pedir feedback direto "
                            "a pelo menos 3 clientes ou avaliadores e aplicar 1 melhoria concreta "
                            "no atendimento, apresentação ou entrega."
                        ),
                        "order_index": 5,
                    },
                    {
                        "title": "Aula 6: Registros financeiros e resultado (lucro ou prejuízo)",
                        "video_provider": "external",
                        "external_video_url": "",
                        "practical_task": (
                            "Preencher o Quadro de resultado do período, anotar todas as entradas "
                            "e saídas por 7 dias seguidos e calcular o resultado parcial ao fim da semana."
                        ),
                        "order_index": 6,
                    },
                    {
                        "title": "Aula 7: Separação de finanças e limites financeiros",
                        "video_provider": "external",
                        "external_video_url": "",
                        "practical_task": (
                            "Definir Regras de separação e limites, manter o registro diário com "
                            "separação entre caixa do negócio e dinheiro pessoal e aplicar 1 limite "
                            "financeiro (prazo, desconto ou recusa educada fora da regra)."
                        ),
                        "order_index": 7,
                    },
                ],
            },
            {
                "title": "Módulo 3: Caixa, Crescimento, Ética e Plano de 90 Dias (Aulas 8 a 10)",
                "order_index": 3,
                "quiz_question": (
                    "Por que um negócio com lucro no papel ainda pode passar aperto no dia a dia?"
                ),
                "quiz_options": (
                    "Por falta de controle de fluxo de caixa, sazonalidade, atrasos ou sem reserva||"
                    "Porque o empreendedor faz projeção de entradas e saídas com antecedência||"
                    "Porque mantém ética comercial e plano de metas para 30, 60 e 90 dias"
                ),
                "quiz_correct_index": 0,
                "quiz_pass_score": 70,
                "lessons": [
                    {
                        "title": "Aula 8: Fluxo de caixa, sazonalidade e reserva",
                        "video_provider": "external",
                        "external_video_url": "",
                        "practical_task": (
                            "Preencher o Radar de caixa e sazonalidade, projetar entradas e saídas "
                            "para os próximos 14 dias e separar o primeiro valor para a reserva de caixa."
                        ),
                        "order_index": 8,
                    },
                    {
                        "title": "Aula 9: Crescimento e hábitos de gestão",
                        "video_provider": "external",
                        "external_video_url": "",
                        "practical_task": (
                            "Montar o Plano de crescimento e rotina semanal, realizar o ritual "
                            "semanal de gestão, cortar 1 desperdício/gasto e falar com 1 pessoa experiente."
                        ),
                        "order_index": 9,
                    },
                    {
                        "title": "Aula 10: Fontes de recursos, ética e plano de 90 dias",
                        "video_provider": "external",
                        "external_video_url": "",
                        "practical_task": (
                            "Preencher Meu plano de 90 dias e ética comercial (metas de 30, 60 e 90 "
                            "dias, fonte de recurso/risco e compromisso ético) e executar o passo de 30 dias."
                        ),
                        "order_index": 10,
                    },
                ],
            },
        ],
    },
    {
        "slug": "gestao-emocional-e-resiliencia",
        "title": "Gestão Emocional e Resiliência no Dia a Dia",
        "area": "Desenvolvimento Pessoal e Resiliência",
        "duration_label": "10 semanas",
        "workload_hours": 15,
        "practical_ratio": "70% prático / 30% teórico",
        "price_mzn": 0.0,
        "summary": (
            "Ferramentas práticas em 10 encontros para autoconhecimento, regulação emocional, "
            "clareza mental, cuidado físico e tomada de decisão no cotidiano."
        ),
        "syllabus": (
            "1. Resiliência, responsabilidade e gratidão; "
            "2. Identidade, autoestima e valor pessoal; "
            "3. Padrões de pensamento e gatilhos; "
            "4. Corpo, energia e autocuidado básico; "
            "5. Estresse, perfeccionismo e atenção plena; "
            "6. Equilíbrio de vida, frustrações e saúde mental; "
            "7. Regulação da raiva e comunicação construtiva; "
            "8. Tomada de decisão sob pressão; "
            "9. Visão de futuro, metas e mentoria; "
            "10. Coerência, relações saudáveis e continuidade."
        ),
        "preview_video_url": "",
        "modules": [
            {
                "title": "Módulo 1: Base Emocional, Identidade, Mente e Corpo (Aulas 1 a 4)",
                "order_index": 1,
                "quiz_question": (
                    "O que ajuda a recuperar clareza e reduzir o cansaço quando surge um problema "
                    "ou crítica no dia a dia?"
                ),
                "quiz_options": (
                    "Focar no que está sob meu controle, separar erro pontual do valor pessoal e cuidar do corpo||"
                    "Tentar controlar a opinião alheia e tratar qualquer falha como fracasso total||"
                    "Ignorar sono, água e descanso até chegar à exaustão"
                ),
                "quiz_correct_index": 0,
                "quiz_pass_score": 70,
                "lessons": [
                    {
                        "title": "Aula 1: Resiliência, responsabilidade e gratidão",
                        "video_provider": "external",
                        "external_video_url": "",
                        "practical_task": (
                            "Fazer o exercício do Círculo de Controle (fora vs. dentro do controle), "
                            "anotar 3 gratidões diárias antes de dormir por 7 dias e checar o círculo "
                            "quando sentir tensão."
                        ),
                        "order_index": 1,
                    },
                    {
                        "title": "Aula 2: Identidade, autoestima e valor pessoal",
                        "video_provider": "external",
                        "external_video_url": "",
                        "practical_task": (
                            "Preencher Valor vs. desempenho, listar 3 pontos fortes próprios e "
                            "registrar uma resposta mais justa diante de erros ou tropeços na semana."
                        ),
                        "order_index": 2,
                    },
                    {
                        "title": "Aula 3: Padrões de pensamento e gatilhos",
                        "video_provider": "external",
                        "external_video_url": "",
                        "practical_task": (
                            "Preencher Meu radar de gatilhos e pensamentos (tudo ou nada, "
                            "catastrofismo, leitura de mente, rotulação) e identificar pelo menos "
                            "2 gatilhos e pensamentos automáticos durante a semana."
                        ),
                        "order_index": 3,
                    },
                    {
                        "title": "Aula 4: Corpo, energia e autocuidado básico",
                        "video_provider": "external",
                        "external_video_url": "",
                        "practical_task": (
                            "Fazer o Check-up da minha energia (sono/descanso, alimentação/água e "
                            "movimento), identificar sinais de cansaço e praticar 1 ajuste físico "
                            "simples na maioria dos dias da semana."
                        ),
                        "order_index": 4,
                    },
                ],
            },
            {
                "title": "Módulo 2: Estresse, Equilíbrio e Comunicação (Aulas 5 a 7)",
                "order_index": 2,
                "quiz_question": (
                    "Qual postura favorece uma comunicação construtiva quando a raiva ou irritação começa a subir?"
                ),
                "quiz_options": (
                    "Fazer uma pausa antes de responder, reconhecer o que está por baixo da raiva e falar com clareza e respeito||"
                    "Reagir no calor do momento e rotular a outra pessoa||"
                    "Guardar tudo em silêncio hostil sem dizer o que precisa ou propõe"
                ),
                "quiz_correct_index": 0,
                "quiz_pass_score": 70,
                "lessons": [
                    {
                        "title": "Aula 5: Estresse, perfeccionismo e atenção plena",
                        "video_provider": "external",
                        "external_video_url": "",
                        "practical_task": (
                            "Preencher Pausa de atenção e alívio da exigência, aplicar 'bom o "
                            "suficiente para avançar' e fazer 1 pausa consciente de 2 a 3 minutos "
                            "por dia com atenção à respiração."
                        ),
                        "order_index": 5,
                    },
                    {
                        "title": "Aula 6: Equilíbrio de vida, frustrações e saúde mental",
                        "video_provider": "external",
                        "external_video_url": "",
                        "practical_task": (
                            "Preencher a Roda do equilíbrio e plano para frustrações, realizar "
                            "1 ação pequena na área mais desequilibrada e ter clareza sobre quando "
                            "buscar apoio profissional de saúde."
                        ),
                        "order_index": 6,
                    },
                    {
                        "title": "Aula 7: Regulação da raiva e comunicação construtiva",
                        "video_provider": "external",
                        "external_video_url": "",
                        "practical_task": (
                            "Preencher Anatomia da raiva e fala construtiva e, ao sentir irritação "
                            "ou raiva na semana, pausar antes de responder e anotar a emoção por baixo."
                        ),
                        "order_index": 7,
                    },
                ],
            },
            {
                "title": "Módulo 3: Decisão sob Pressão, Futuro e Continuidade (Aulas 8 a 10)",
                "order_index": 3,
                "quiz_question": (
                    "Na tomada de decisão sob pressão, qual sequência ajuda a evitar escolhas impulsivas?"
                ),
                "quiz_options": (
                    "Separar fatos de suposições, acalmar o corpo, listar opções e escolher o passo mais sensato||"
                    "Agir imediatamente no auge da tensão sem avaliar alternativas||"
                    "Assumir que só existe uma saída possível e ignorar os riscos"
                ),
                "quiz_correct_index": 0,
                "quiz_pass_score": 70,
                "lessons": [
                    {
                        "title": "Aula 8: Tomada de decisão sob pressão",
                        "video_provider": "external",
                        "external_video_url": "",
                        "practical_task": (
                            "Preencher Passo a passo de decisão sob pressão (fatos, pausa/calma, "
                            "3 opções e escolha inicial) e aplicar o método diante de um problema "
                            "ou escolha da semana."
                        ),
                        "order_index": 8,
                    },
                    {
                        "title": "Aula 9: Visão de futuro, metas e mentoria",
                        "video_provider": "external",
                        "external_video_url": "",
                        "practical_task": (
                            "Preencher Minha visão, metas e rede de apoio, dar o primeiro passo em "
                            "1 meta emocional/autocuidado e 1 meta prática, e conversar com pessoa "
                            "de confiança ou dupla."
                        ),
                        "order_index": 9,
                    },
                    {
                        "title": "Aula 10: Coerência, relações saudáveis e continuidade",
                        "video_provider": "external",
                        "external_video_url": "",
                        "practical_task": (
                            "Preencher Coerência, relações e plano de continuidade, manter 1 hábito "
                            "diário de autocuidado/reflexão por 30 dias e revisar o plano semanalmente."
                        ),
                        "order_index": 10,
                    },
                ],
            },
        ],
    },
]


def _delete_existing(db, slug: str) -> None:
    course = db.query(Course).filter(Course.slug == slug).first()
    if course:
        db.delete(course)
        db.commit()


def run_seed_book_courses() -> None:
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        for item in BOOK_COURSES_SEED:
            _delete_existing(db, item["slug"])

            course = Course(
                slug=item["slug"],
                title=item["title"],
                area=item["area"],
                duration_label=item["duration_label"],
                workload_hours=item["workload_hours"],
                practical_ratio=item["practical_ratio"],
                price_mzn=item["price_mzn"],
                summary=item["summary"],
                syllabus=item["syllabus"],
                preview_video_url=item["preview_video_url"],
            )

            for mod in item["modules"]:
                module = Module(
                    title=mod["title"],
                    order_index=mod["order_index"],
                    quiz_question=mod["quiz_question"],
                    quiz_options=mod["quiz_options"],
                    quiz_correct_index=mod["quiz_correct_index"],
                    quiz_pass_score=mod["quiz_pass_score"],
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
        print(
            "Seed concluído: cursos 'Empreendedorismo Prático' e "
            "'Gestão Emocional e Resiliência no Dia a Dia' cadastrados com 3 módulos e 10 aulas cada."
        )
    finally:
        db.close()


if __name__ == "__main__":
    run_seed_book_courses()
