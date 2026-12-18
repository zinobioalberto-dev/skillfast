from app.core.database import Base, SessionLocal, engine
from app.models import Course, Lesson, Module

SKILLFAST_SEED = [
    {
        "slug": "confeitaria-bolos-e-doces",
        "title": "Confeitaria Prática: Bolos e Sobremesas",
        "area": "Gastronomia",
        "duration_label": "2 semanas",
        "workload_hours": 24,
        "practical_ratio": "70% prático / 30% teórico",
        "price_mzn": 2500.0,
        "summary": "Curso prático e direto ao ponto para preparar, rechear, cobrir e precificar bolos e doces com foco em venda rápida.",
        "syllabus": "Higiene e preparo; Massas e recheios práticos; Coberturas e acabamento; Precificação e vendas por encomenda.",
        "preview_video_url": "https://www.youtube.com/embed/dQw4w9WgXcQ",
        "modules": [
            {
                "title": "Módulo 1: Massas, Recheios e Acabamento",
                "order_index": 1,
                "quiz_question": "Na confeitaria prática para venda, o que ajuda a manter o padrão e o lucro em cada encomenda?",
                "quiz_options": (
                    "Pesar ingredientes, anotar tempos/rendimentos e calcular custo por receita||"
                    "Improvisar medidas sem anotar custos||"
                    "Decorar sem verificar estabilidade da cobertura"
                ),
                "quiz_correct_index": 0,
                "quiz_pass_score": 70,
                "lessons": [
                    {
                        "title": "Aula 1: Preparo prático de massa base e recheio firme",
                        "video_provider": "vimeo",
                        "external_video_url": "https://player.vimeo.com/video/123456789",
                        "practical_task": "Executar uma receita completa de massa e recheio, medindo rendimento e tempo de preparo.",
                        "order_index": 1,
                    },
                    {
                        "title": "Aula 2: Nivelamento, cobertura e finalização comercial",
                        "video_provider": "vimeo",
                        "external_video_url": "https://player.vimeo.com/video/987654321",
                        "practical_task": "Montar e finalizar um bolo aplicando camada de contenção, cobertura lisa e cálculo de preço.",
                        "order_index": 2,
                    },
                ],
            }
        ],
    },
    {
        "slug": "pacote-office-produtividade",
        "title": "Pacote Office Aplicado ao Trabalho",
        "area": "Informática",
        "duration_label": "1 mês",
        "workload_hours": 36,
        "practical_ratio": "70% prático / 30% teórico",
        "price_mzn": 3000.0,
        "summary": "Aprenda na prática planilhas, documentos profissionais e apresentações para rotinas administrativas, comerciais e de apoio a negócios.",
        "syllabus": "Documentos organizados; Planilhas com fórmulas e controles; Apresentações objetivas; Rotina de escritório.",
        "preview_video_url": "",
        "modules": [
            {
                "title": "Módulo 1: Planilhas, Documentos e Apresentações",
                "order_index": 1,
                "quiz_question": "Qual prática torna uma planilha de controle financeiro ou de vendas mais confiável no dia a dia?",
                "quiz_options": (
                    "Usar células separadas para dados/fórmulas e revisar totais com consistência||"
                    "Digitar valores já somados manualmente em todas as linhas||"
                    "Misturar textos longos e números na mesma coluna sem critério"
                ),
                "quiz_correct_index": 0,
                "quiz_pass_score": 70,
                "lessons": [
                    {
                        "title": "Aula 1: Planilhas de controle, fórmulas essenciais e filtros",
                        "video_provider": "youtube_unlisted",
                        "external_video_url": "https://www.youtube.com/embed/dQw4w9WgXcQ",
                        "practical_task": "Montar uma planilha de entradas, saídas e saldo com fórmulas automáticas e filtros.",
                        "order_index": 1,
                    },
                    {
                        "title": "Aula 2: Relatórios claros e slides objetivos",
                        "video_provider": "youtube_unlisted",
                        "external_video_url": "https://www.youtube.com/embed/dQw4w9WgXcQ",
                        "practical_task": "Transformar os dados da planilha em um resumo em texto e uma apresentação curta.",
                        "order_index": 2,
                    },
                ],
            }
        ],
    },
    {
        "slug": "maquiagem-profissional-pratica",
        "title": "Maquiagem Profissional na Prática",
        "area": "Estética",
        "duration_label": "1 semana",
        "workload_hours": 16,
        "practical_ratio": "70% prático / 30% teórico",
        "price_mzn": 2000.0,
        "summary": "Formação rápida e prática em preparação de pele, técnicas sociais e atendimento para iniciar atendimentos com segurança.",
        "syllabus": "Higiene e pincéis; Preparação de pele e tons; Maquiagem social; Acabamento e atendimento.",
        "preview_video_url": "",
        "modules": [
            {
                "title": "Módulo 1: Preparação de Pele e Execução Prática",
                "order_index": 1,
                "quiz_question": "Por que a preparação da pele e a higienização dos materiais são etapas fundamentais antes da maquiagem?",
                "quiz_options": (
                    "Garantem higiene/segurança, melhor aderência dos produtos e maior durabilidade||"
                    "Substituem a escolha do tom da base||"
                    "Servem apenas para alongar o tempo de atendimento"
                ),
                "quiz_correct_index": 0,
                "quiz_pass_score": 70,
                "lessons": [
                    {
                        "title": "Aula 1: Higienização, hidratação, escolha de base e correções",
                        "video_provider": "cloudflare_stream",
                        "external_video_url": "https://www.youtube.com/embed/dQw4w9WgXcQ",
                        "practical_task": "Preparar a pele e testar a adaptação do tom antes de aplicar a cobertura completa.",
                        "order_index": 1,
                    },
                    {
                        "title": "Aula 2: Olhos, contornos, selagem e finalização",
                        "video_provider": "cloudflare_stream",
                        "external_video_url": "https://www.youtube.com/embed/dQw4w9WgXcQ",
                        "practical_task": "Concluir uma proposta de maquiagem social verificando simetria, esfumado e fixação.",
                        "order_index": 2,
                    },
                ],
            }
        ],
    },
    {
        "slug": "manutencao-de-motos",
        "title": "Manutenção Prática de Motos",
        "area": "Mecânica",
        "duration_label": "1 mês",
        "workload_hours": 40,
        "practical_ratio": "70% prático / 30% teórico",
        "price_mzn": 3500.0,
        "summary": "Treinamento prático focado em revisão preventiva, segurança e diagnóstico de falhas comuns em motocicletas.",
        "syllabus": "Segurança e ferramentas; Óleo, filtros e transmissão; Freios e suspensão; Diagnóstico de falhas.",
        "preview_video_url": "",
        "modules": [
            {
                "title": "Módulo 1: Revisão Preventiva e Diagnóstico",
                "order_index": 1,
                "quiz_question": "Qual é o principal objetivo da revisão preventiva periódica em motocicletas?",
                "quiz_options": (
                    "Prevenir falhas mecânicas, aumentar a segurança e prolongar a vida útil dos componentes||"
                    "Esperar a peça quebrar totalmente para trocar||"
                    "Ignorar níveis de óleo e desgaste de freios até ouvir ruído alto"
                ),
                "quiz_correct_index": 0,
                "quiz_pass_score": 70,
                "lessons": [
                    {
                        "title": "Aula 1: Check-list preventivo, troca de óleo e corrente/transmissão",
                        "video_provider": "vimeo",
                        "external_video_url": "https://player.vimeo.com/video/123456789",
                        "practical_task": "Preencher um check-list preventivo verificando óleo, folga de corrente, pneus e luzes.",
                        "order_index": 1,
                    },
                    {
                        "title": "Aula 2: Freios, bateria/elétrica básica e diagnóstico de partida",
                        "video_provider": "vimeo",
                        "external_video_url": "https://player.vimeo.com/video/987654321",
                        "practical_task": "Simular um diagnóstico passo a passo para falha de partida e inspeção de freios.",
                        "order_index": 2,
                    },
                ],
            }
        ],
    },
    {
        "slug": "marketing-digital-basico",
        "title": "Marketing Digital Básico para Resultados",
        "area": "Negócios",
        "duration_label": "15 dias",
        "workload_hours": 20,
        "practical_ratio": "70% prático / 30% teórico",
        "price_mzn": 2200.0,
        "summary": "Aprenda a montar ofertas diretas, criar conteúdos práticos e atender interessados para gerar vendas no dia a dia.",
        "syllabus": "Proposta de valor e público; Conteúdo prático para redes; Captação e atendimento; Rotina de vendas.",
        "preview_video_url": "",
        "modules": [
            {
                "title": "Módulo 1: Oferta Clara, Conteúdo e Atendimento",
                "order_index": 1,
                "quiz_question": "O que torna uma publicação ou oferta mais eficaz para gerar respostas e vendas?",
                "quiz_options": (
                    "Mostrar o benefício prático claro, o público atendido e um próximo passo simples||"
                    "Publicar sem dizer o que é, para quem serve ou como comprar||"
                    "Depender apenas de postagens aleatórias sem responder interessados"
                ),
                "quiz_correct_index": 0,
                "quiz_pass_score": 70,
                "lessons": [
                    {
                        "title": "Aula 1: Definindo oferta prática, dor do cliente e chamada para ação",
                        "video_provider": "youtube_unlisted",
                        "external_video_url": "https://www.youtube.com/embed/dQw4w9WgXcQ",
                        "practical_task": "Escrever uma oferta completa com benefício prático, preço/condição e chamada para ação.",
                        "order_index": 1,
                    },
                    {
                        "title": "Aula 2: Roteiro de conteúdo curto e fechamento no atendimento",
                        "video_provider": "youtube_unlisted",
                        "external_video_url": "https://www.youtube.com/embed/dQw4w9WgXcQ",
                        "practical_task": "Criar um roteiro de postagem curta e um script de resposta para dúvidas frequentes.",
                        "order_index": 2,
                    },
                ],
            }
        ],
    },
    {
        "slug": "empreendedorismo-pratico",
        "title": "Empreendedorismo Prático",
        "area": "Empreendedorismo e Negócios",
        "duration_label": "10 semanas",
        "workload_hours": 15,
        "practical_ratio": "70% prático / 30% teórico",
        "price_mzn": 0.0,
        "summary": "Guia prático em 10 encontros para iniciar, precificar, vender, controlar o caixa e fazer crescer um pequeno negócio.",
        "syllabus": (
            "1. Propósito, diagnóstico e diário de bordo; "
            "2. Necessidades do cliente e oportunidade de mercado; "
            "3. Custos, margem e precificação; "
            "4. Cliente-alvo, proposta de valor e primeira venda; "
            "5. Atendimento, retenção e melhoria contínua; "
            "6. Registros financeiros e resultado; "
            "7. Separação de finanças e limites financeiros; "
            "8. Fluxo de caixa, sazonalidade e reserva; "
            "9. Crescimento e hábitos de gestão; "
            "10. Fontes de recursos, ética e plano de 90 dias."
        ),
        "preview_video_url": "",
        "modules": [
            {
                "title": "Trilha Completa — 10 Aulas Práticas",
                "order_index": 1,
                "quiz_question": "Qual das seguintes atitudes é essencial para validar uma ideia de negócio antes de investir?",
                "quiz_options": (
                    "Conversar com clientes reais, testar a proposta em pequena escala e medir a resposta||"
                    "Investir todo o capital em estoque antes de vender a primeira unidade||"
                    "Copiar exatamente o que o concorrente faz sem adaptar ao seu público"
                ),
                "quiz_correct_index": 0,
                "quiz_pass_score": 70,
                "lessons": [
                    {
                        "title": "Aula 1: Propósito, diagnóstico e diário de bordo",
                        "video_provider": "external",
                        "external_video_url": "",
                        "practical_task": "Preencher o Diagnóstico Inicial, montar o Diário de Bordo e anotar 3 problemas ou reclamações observados na semana.",
                        "order_index": 1,
                    },
                    {
                        "title": "Aula 2: Necessidades do cliente e oportunidade de mercado",
                        "video_provider": "external",
                        "external_video_url": "",
                        "practical_task": "Preencher o Mapa de problemas e diferenciais e conversar com ao menos 3 potenciais clientes.",
                        "order_index": 2,
                    },
                    {
                        "title": "Aula 3: Custos, margem e precificação",
                        "video_provider": "external",
                        "external_video_url": "",
                        "practical_task": "Calcular custo, margem e preço de venda de um produto ou serviço seu, usando a planilha fornecida.",
                        "order_index": 3,
                    },
                    {
                        "title": "Aula 4: Cliente-alvo, proposta de valor e primeira venda",
                        "video_provider": "external",
                        "external_video_url": "",
                        "practical_task": "Escrever a proposta de valor em uma frase e fazer a primeira oferta real a um cliente.",
                        "order_index": 4,
                    },
                    {
                        "title": "Aula 5: Atendimento, retenção e melhoria contínua",
                        "video_provider": "external",
                        "external_video_url": "",
                        "practical_task": "Criar um roteiro de atendimento (saudação, escuta, proposta, fechamento) e aplicar com um cliente real.",
                        "order_index": 5,
                    },
                    {
                        "title": "Aula 6: Registros financeiros e resultado (lucro ou prejuízo)",
                        "video_provider": "external",
                        "external_video_url": "",
                        "practical_task": "Registrar todas as entradas e saídas da semana na planilha de controle e calcular o resultado.",
                        "order_index": 6,
                    },
                    {
                        "title": "Aula 7: Separação de finanças e limites financeiros",
                        "video_provider": "external",
                        "external_video_url": "",
                        "practical_task": "Definir o pró-labore, separar contas pessoais das do negócio e registrar a regra no Diário de Bordo.",
                        "order_index": 7,
                    },
                    {
                        "title": "Aula 8: Fluxo de caixa, sazonalidade e reserva",
                        "video_provider": "external",
                        "external_video_url": "",
                        "practical_task": "Projetar o fluxo de caixa dos próximos 30 dias e definir o valor da reserva de emergência.",
                        "order_index": 8,
                    },
                    {
                        "title": "Aula 9: Crescimento e hábitos de gestão",
                        "video_provider": "external",
                        "external_video_url": "",
                        "practical_task": "Escolher 3 indicadores-chave (ex.: vendas, ticket médio, custo de aquisição) e definir meta semanal para cada.",
                        "order_index": 9,
                    },
                    {
                        "title": "Aula 10: Fontes de recursos, ética e plano de 90 dias",
                        "video_provider": "external",
                        "external_video_url": "",
                        "practical_task": "Elaborar o Plano de 90 Dias com metas, ações, responsáveis e datas; revisar ética e compliance.",
                        "order_index": 10,
                    },
                ],
            }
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
        "summary": "Ferramentas práticas em 10 encontros para autoconhecimento, regulação emocional, clareza mental e tomada de decisão.",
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
                "title": "Trilha Completa — 10 Aulas Práticas",
                "order_index": 1,
                "quiz_question": "Qual prática ajuda a regular emoções antes de reagir em situações de pressão?",
                "quiz_options": (
                    "Pausar, respirar e nomear a emoção antes de agir||"
                    "Ignorar a emoção e seguir sem pausa||"
                    "Reagir de forma impulsiva para liberar tensão"
                ),
                "quiz_correct_index": 0,
                "quiz_pass_score": 70,
                "lessons": [
                    {
                        "title": "Aula 1: Resiliência, responsabilidade e gratidão",
                        "video_provider": "external",
                        "external_video_url": "",
                        "practical_task": "Fazer o exercício do Círculo de Controle e anotar 3 gratidões diárias por 7 dias.",
                        "order_index": 1,
                    },
                    {
                        "title": "Aula 2: Identidade, autoestima e valor pessoal",
                        "video_provider": "external",
                        "external_video_url": "",
                        "practical_task": "Preencher Valor vs. desempenho e registrar respostas mais justas diante de erros ou críticas.",
                        "order_index": 2,
                    },
                    {
                        "title": "Aula 3: Padrões de pensamento e gatilhos",
                        "video_provider": "external",
                        "external_video_url": "",
                        "practical_task": "Identificar 3 pensamentos automáticos negativos e reescrevê-los de forma mais realista.",
                        "order_index": 3,
                    },
                    {
                        "title": "Aula 4: Corpo, energia e autocuidado básico",
                        "video_provider": "external",
                        "external_video_url": "",
                        "practical_task": "Registrar sono, alimentação e pausas por 3 dias e ajustar um hábito que drene energia.",
                        "order_index": 4,
                    },
                    {
                        "title": "Aula 5: Estresse, perfeccionismo e atenção plena",
                        "video_provider": "external",
                        "external_video_url": "",
                        "practical_task": "Praticar 5 minutos de respiração consciente (4-7-8) antes de uma situação estressante e anotar o efeito.",
                        "order_index": 5,
                    },
                    {
                        "title": "Aula 6: Equilíbrio de vida, frustrações e saúde mental",
                        "video_provider": "external",
                        "external_video_url": "",
                        "practical_task": "Desenhar a Roda da Vida, identificar a área mais desequilibrada e definir uma micro-ação de melhoria.",
                        "order_index": 6,
                    },
                    {
                        "title": "Aula 7: Regulação da raiva e comunicação construtiva",
                        "video_provider": "external",
                        "external_video_url": "",
                        "practical_task": "Aplicar a técnica PARAR (Pausar, Avaliar, Responder) numa situação de irritação e registrar o resultado.",
                        "order_index": 7,
                    },
                    {
                        "title": "Aula 8: Tomada de decisão sob pressão",
                        "video_provider": "external",
                        "external_video_url": "",
                        "practical_task": "Usar a matriz de decisão (urgente/importante) para uma decisão real pendente e definir o próximo passo.",
                        "order_index": 8,
                    },
                    {
                        "title": "Aula 9: Visão de futuro, metas e mentoria",
                        "video_provider": "external",
                        "external_video_url": "",
                        "practical_task": "Escrever a visão de 12 meses, definir 3 metas SMART e identificar um mentor ou parceiro de accountability.",
                        "order_index": 9,
                    },
                    {
                        "title": "Aula 10: Coerência, relações saudáveis e continuidade",
                        "video_provider": "external",
                        "external_video_url": "",
                        "practical_task": "Revisar o Diário de Bordo, consolidar aprendizados e definir o plano de continuidade (hábitos semanais).",
                        "order_index": 10,
                    },
                ],
            }
        ],
    },
]


def run_seed() -> None:
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        for item in SKILLFAST_SEED:
            existing = db.query(Course).filter(Course.slug == item["slug"]).first()
            if existing:
                continue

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
        print("Seed concluído: 7 cursos da SkillFast cadastrados com módulos, aulas e avaliações.")
    finally:
        db.close()


if __name__ == "__main__":
    run_seed()
