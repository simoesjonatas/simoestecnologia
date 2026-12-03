from datetime import date
from urllib.parse import quote


WHATSAPP_NUMBER = "5521971347985"
WHATSAPP_MESSAGE = "Olá, quero conversar sobre uma solução personalizada para minha organização."

SITE = {
    "name": "Simões Tecnologia",
    "domain": "https://simoesti.com.br",
    "title": "Simões Tecnologia | Sistemas personalizados para empresas",
    "description": (
        "Desenvolvimento de sistemas web e aplicativos para iOS e Android sob medida: cardápio digital e pedidos, "
        "atendimento e CRM no WhatsApp, cobranças, controle de produção, condomínios, "
        "igrejas e eventos."
    ),
    "asset_version": "20261203-2",
    "email": "",
    "whatsapp_number": WHATSAPP_NUMBER,
    "whatsapp_url": f"https://wa.me/{WHATSAPP_NUMBER}?text={quote(WHATSAPP_MESSAGE)}",
}

NAV_ITEMS = [
    {"label": "Início", "href": "/"},
    {"label": "Soluções", "href": "/#solucoes"},
    {"label": "Serviços", "href": "/#servicos"},
    {"label": "Sobre", "href": "/#sobre"},
    {"label": "Contato", "href": "/#contato"},
]

CONTACT_SOLUTION_CHOICES = [
    ("sistema-personalizado", "Desenvolvimento de sistema personalizado"),
    ("pedenexo", "Cardápio digital e pedidos - PedeNexo"),
    ("lead-nexo", "Atendimento e CRM no WhatsApp - Lead Nexo"),
    ("gestao-encomendas", "Gestão de encomendas"),
    ("gestao-cobrancas", "Gestão de cobranças"),
    ("fabriq", "Controle de fábrica - Fabriq"),
    ("gestao-escalas", "Gestão de escalas"),
    ("controle-entrada-saida", "Controle de entrada e saída"),
    ("acolhimento", "Acolhimento e acompanhamento de pessoas"),
    ("cantina", "Pedidos para cantina e eventos"),
    ("presenca-facial", "Presença por reconhecimento facial"),
    ("integracao-automacao", "Integração ou automação"),
    ("consultoria-tecnica", "Consultoria técnica"),
    ("outro", "Outro"),
]

PILLARS = [
    {
        "label": "01",
        "title": "Entendimento do negócio",
        "text": "Analisamos o processo antes de definir a tecnologia.",
    },
    {
        "label": "02",
        "title": "Desenvolvimento personalizado",
        "text": "Criamos sistemas de acordo com as necessidades reais de cada operação.",
    },
    {
        "label": "03",
        "title": "Evolução contínua",
        "text": "As soluções podem crescer e receber novos recursos conforme o negócio evolui.",
    },
]

SOLUTION_CATEGORIES = [
    {"key": "vendas", "label": "Vendas e atendimento"},
    {"key": "operacao", "label": "Operação e gestão"},
    {"key": "comunidades", "label": "Igrejas e comunidades"},
]

SOLUTIONS = [
    {
        "slug": "pedenexo",
        "category": "vendas",
        "contact_choice": "pedenexo",
        "name": "PedeNexo",
        "subtitle": "Cardápio digital e pedidos para foodservice",
        "icon": "PN",
        "accent": "red",
        "short_description": (
            "Plataforma multiloja para cardápio digital, pedidos, entrega e operação "
            "de restaurantes, lanchonetes e deliveries."
        ),
        "problem": (
            "Pedidos recebidos por mensagens soltas geram erros de anotação, demora no "
            "atendimento e pouca visibilidade sobre o que está em preparo, em entrega ou pago."
        ),
        "solution": (
            "O PedeNexo oferece uma loja própria com cardápio, carrinho e checkout, e um "
            "painel para o lojista acompanhar cada pedido do recebimento à entrega."
        ),
        "highlight": "Do cardápio ao pedido entregue, em um único fluxo.",
        "features": [
            "Cardápio digital com link próprio da loja",
            "Produtos com variações e complementos",
            "Carrinho e checkout pelo celular",
            "Cobrança via Pix",
            "Áreas e taxas de entrega",
            "Acompanhamento do pedido pelo cliente",
            "Painel de operação com impressão de pedidos",
            "Avisos do pedido pelo WhatsApp",
            "Relatórios de vendas e produtos",
            "Várias marcas e lojas na mesma conta",
            "Perfis de acesso por função",
        ],
        "audience": [
            "Restaurantes",
            "Lanchonetes e pizzarias",
            "Deliveries",
            "Redes com várias lojas",
        ],
        "benefits": [
            "Menos erros na anotação dos pedidos",
            "Canal próprio de vendas para a loja",
            "Operação e entrega acompanhadas em tempo real",
        ],
        "mockup": {
            "title": "Pedidos da loja",
            "primary": "Pedido em preparo",
            "rows": ["Pedido recebido", "Pagamento confirmado", "Saiu para entrega"],
            "tags": ["Cardápio", "Pix", "Entrega"],
        },
    },
    {
        "slug": "lead-nexo",
        "category": "vendas",
        "contact_choice": "lead-nexo",
        "name": "Lead Nexo",
        "subtitle": "Atendimento e CRM no WhatsApp",
        "icon": "LN",
        "accent": "teal",
        "short_description": (
            "Central de atendimento pelo WhatsApp com vários atendentes, funil de leads, "
            "cadastro de clientes e agenda em um só lugar."
        ),
        "problem": (
            "Quando o WhatsApp da empresa fica em um único celular, conversas se perdem, "
            "ninguém sabe quem está atendendo quem e os leads ficam sem acompanhamento."
        ),
        "solution": (
            "O Lead Nexo conecta os números da empresa e distribui as conversas entre a "
            "equipe, ligando cada contato ao seu cadastro, ao funil de vendas e à agenda."
        ),
        "highlight": "Atendimento, leads e agenda no mesmo painel.",
        "features": [
            "Conexão de números por QR Code",
            "Central de conversas em tempo real",
            "Fotos, áudios, vídeos e documentos",
            "Assumir, transferir e finalizar atendimentos",
            "Departamentos e distribuição automática",
            "Notas internas e respostas rápidas",
            "Cadastro de clientes",
            "Funil de leads com valor estimado",
            "Histórico de cada lead",
            "Agenda de compromissos",
            "Dashboard de atendimento",
            "Várias empresas e unidades",
        ],
        "audience": [
            "Equipes comerciais",
            "Centrais de atendimento",
            "Clínicas e prestadores de serviço",
            "Empresas com várias unidades",
        ],
        "benefits": [
            "Nenhuma conversa sem responsável",
            "Histórico do cliente sempre à mão",
            "Visão do funil e do desempenho da equipe",
        ],
        "mockup": {
            "title": "Central de atendimento",
            "primary": "Conversa em atendimento",
            "rows": ["Nova conversa na fila", "Lead qualificado", "Retorno agendado"],
            "tags": ["WhatsApp", "Funil", "Agenda"],
        },
    },
    {
        "slug": "encomendas-condominio",
        "category": "operacao",
        "contact_choice": "gestao-encomendas",
        "name": "CondoEntrega",
        "subtitle": "Gestão de encomendas para condomínios",
        "icon": "CE",
        "accent": "cyan",
        "short_description": (
            "Sistema para registrar, organizar e acompanhar o recebimento e a retirada "
            "de encomendas em condomínios."
        ),
        "problem": (
            "Portarias que dependem de livros, planilhas ou mensagens soltas perdem "
            "rastreabilidade e tornam a retirada de encomendas mais lenta."
        ),
        "solution": (
            "O CondoEntrega centraliza moradores, unidades, entradas, retiradas e histórico "
            "de movimentações em um fluxo digital preparado para a rotina da portaria."
        ),
        "highlight": "Rastreabilidade da portaria até a retirada.",
        "features": [
            "Cadastro de moradores e unidades",
            "Registro de encomendas na portaria",
            "Identificação de quem recebeu",
            "Notificação de encomenda disponível",
            "Confirmação de retirada",
            "Histórico de movimentações",
            "Redução de papéis e controles manuais",
            "Rastreabilidade das entregas",
        ],
        "audience": [
            "Condomínios residenciais",
            "Condomínios comerciais",
            "Administradoras",
            "Empresas de portaria",
        ],
        "benefits": [
            "Organização da rotina da portaria",
            "Consulta rápida por morador ou unidade",
            "Mais segurança no registro de retirada",
        ],
        "mockup": {
            "title": "Fila de encomendas",
            "primary": "Aguardando retirada",
            "rows": ["Unidade 1204", "Recebida na portaria", "Retirada confirmada"],
            "tags": ["Portaria", "Morador", "Histórico"],
        },
    },
    {
        "slug": "gestao-cobrancas",
        "category": "operacao",
        "contact_choice": "gestao-cobrancas",
        "name": "Gestão de Cobranças",
        "subtitle": "Controle financeiro centralizado",
        "icon": "R$",
        "accent": "blue",
        "short_description": (
            "Plataforma para centralizar cobranças, acompanhar boletos e facilitar o "
            "controle financeiro da organização."
        ),
        "problem": (
            "Cobranças acompanhadas manualmente exigem conferências constantes, dificultam "
            "a priorização e espalham informações financeiras por vários controles."
        ),
        "solution": (
            "A plataforma reúne cobranças, vencimentos, histórico por cliente e relatórios "
            "em um ambiente único, com integrações financeiras quando aplicável."
        ),
        "highlight": "Cobranças, boletos e histórico em um só fluxo.",
        "features": [
            "Geração e acompanhamento de cobranças",
            "Controle de boletos pendentes, pagos e vencidos",
            "Consulta por cliente",
            "Histórico financeiro",
            "Organização de vencimentos",
            "Relatórios",
            "Redução do acompanhamento manual",
            "Integração com serviços financeiros quando aplicável",
        ],
        "audience": [
            "Empresas",
            "Organizações",
            "Associações",
            "Times financeiros",
        ],
        "benefits": [
            "Visão organizada dos vencimentos",
            "Menos dependência de planilhas",
            "Acompanhamento financeiro mais claro",
        ],
        "mockup": {
            "title": "Painel de cobranças",
            "primary": "Vencimentos organizados",
            "rows": ["Cliente selecionado", "Boleto pendente", "Histórico financeiro"],
            "tags": ["Pendentes", "Pagos", "Relatórios"],
        },
    },
    {
        "slug": "fabriq",
        "category": "operacao",
        "contact_choice": "fabriq",
        "name": "Fabriq",
        "subtitle": "Controle digital das etapas de produção",
        "icon": "FQ",
        "accent": "green",
        "short_description": (
            "Sistema desenvolvido para acompanhar processos de uma fábrica desde o "
            "recebimento da matéria-prima até a liberação do produto final."
        ),
        "problem": (
            "Operações industriais com registros descentralizados têm dificuldade para "
            "acompanhar lotes, evidências, qualidade, temperatura, limpeza e aprovações."
        ),
        "solution": (
            "O Fabriq centraliza as etapas produtivas, documentos e resultados laboratoriais, "
            "aumentando a rastreabilidade e a organização da operação."
        ),
        "highlight": "Informações produtivas centralizadas e rastreáveis.",
        "features": [
            "Controle de produção",
            "Rastreabilidade de lotes",
            "Registro de matérias-primas",
            "Controle de qualidade",
            "Liberação de produtos",
            "Armazenamento de resultados laboratoriais",
            "Controle de temperatura",
            "Registros de limpeza e manutenção",
            "Aprovações eletrônicas",
            "Histórico das etapas produtivas",
            "Organização de documentos e evidências",
        ],
        "audience": [
            "Fábricas",
            "Indústrias",
            "Laboratórios internos",
            "Equipes de qualidade",
        ],
        "benefits": [
            "Rastreabilidade entre etapas",
            "Menos controles paralelos",
            "Documentação mais organizada",
        ],
        "mockup": {
            "title": "Ordem de produção",
            "primary": "Etapa em validação",
            "rows": ["Matéria-prima registrada", "Temperatura anotada", "Qualidade em análise"],
            "tags": ["Lotes", "Evidências", "Aprovações"],
        },
    },
    {
        "slug": "connect-pibvp",
        "category": "comunidades",
        "contact_choice": "gestao-escalas",
        "name": "Connect PIBVP",
        "subtitle": "Gerenciamento de equipes e escalas",
        "icon": "EV",
        "accent": "violet",
        "short_description": (
            "Sistema com aplicativo para iOS e Android, criado para organizar voluntários, "
            "equipes, eventos e escalas da PIBVP."
        ),
        "problem": (
            "Equipes, eventos e escalas organizados por mensagens soltas dificultam "
            "confirmações, comunicação e acompanhamento dos compromissos."
        ),
        "solution": (
            "O Connect PIBVP organiza usuários, equipes, eventos, escalas e confirmações "
            "em um fluxo claro, com aplicativo para iPhone e Android na mão de cada voluntário."
        ),
        "highlight": "Equipes, eventos e confirmações em um ambiente centralizado.",
        "features": [
            "Aplicativo para iOS (Apple) e Android",
            "Cadastro de usuários",
            "Organização de equipes",
            "Criação de eventos",
            "Montagem de escalas",
            "Visualização de compromissos",
            "Notificações",
            "Confirmação de participação",
            "Organização por função ou ministério",
            "Comunicação centralizada",
            "Acompanhamento das atividades",
        ],
        "audience": [
            "Organizações",
            "Comunidades",
            "Equipes de voluntários",
            "Coordenações de eventos",
        ],
        "benefits": [
            "Escalas mais claras",
            "Confirmação de participação",
            "Comunicação menos dispersa",
        ],
        "mockup": {
            "title": "Agenda de equipes",
            "primary": "Escala publicada",
            "rows": ["Equipe organizada", "Evento agendado", "Participação confirmada"],
            "tags": ["iOS e Android", "Equipes", "Eventos"],
        },
    },
    {
        "slug": "ebf-checkin",
        "category": "comunidades",
        "contact_choice": "controle-entrada-saida",
        "name": "EBF Check-in",
        "subtitle": "Entrada e saída segura de crianças",
        "icon": "QR",
        "accent": "amber",
        "short_description": (
            "Sistema para controlar o cadastro, a entrada, a permanência e a saída de "
            "crianças durante eventos."
        ),
        "problem": (
            "Recepções com muitas crianças precisam registrar responsáveis, alergias, "
            "turmas, entrada e saída sem depender de papéis difíceis de consultar."
        ),
        "solution": (
            "O EBF Check-in estrutura o fluxo de cadastro, identificação, presença e "
            "checkout, registrando o responsável autorizado na saída."
        ),
        "highlight": "Check-in, identificação e checkout com rastreabilidade.",
        "features": [
            "Cadastro das crianças",
            "Cadastro de responsáveis",
            "Registro de alergias e informações importantes",
            "Separação por turma",
            "Check-in",
            "Geração de identificação",
            "Utilização de QR Code",
            "Impressão de etiquetas",
            "Controle de presença",
            "Checkout com registro do responsável",
            "Histórico de entrada e saída",
            "Relatórios por turma e por evento",
        ],
        "audience": [
            "Eventos infantis",
            "Organizações",
            "Equipes de recepção",
            "Coordenações de turma",
        ],
        "benefits": [
            "Mais organização",
            "Agilidade na recepção",
            "Rastreabilidade",
            "Segurança na entrega ao responsável autorizado",
        ],
        "mockup": {
            "title": "Check-in do evento",
            "primary": "Identificação gerada",
            "rows": ["Criança cadastrada", "Responsável autorizado", "Checkout registrado"],
            "tags": ["QR Code", "Turmas", "Etiquetas"],
        },
    },
    {
        "slug": "acolhimento-pibvp",
        "category": "comunidades",
        "contact_choice": "acolhimento",
        "name": "Acolhimento PIBVP",
        "subtitle": "Acolhimento e acompanhamento de pessoas",
        "icon": "AC",
        "accent": "rose",
        "short_description": (
            "Sistema para cadastrar visitantes, acompanhar cada pessoa e manter o contato "
            "pelo WhatsApp de forma organizada."
        ),
        "problem": (
            "Fichas em papel e contatos espalhados em celulares fazem com que visitantes "
            "fiquem sem retorno e a equipe não saiba quem já foi acompanhado."
        ),
        "solution": (
            "O sistema reúne o cadastro, a linha do tempo de cada pessoa, as mensagens e a "
            "agenda de atendimentos, com cada caso atribuído a um responsável da equipe."
        ),
        "highlight": "Do primeiro contato ao acompanhamento, sem ninguém esquecido.",
        "features": [
            "Cadastro de visitantes por QR Code",
            "Ficha e linha do tempo de cada pessoa",
            "Mensagens de boas-vindas pelo WhatsApp",
            "Fila e envio de mensagens em massa",
            "Atendimento automático com apoio de IA",
            "Questionários personalizados",
            "Agenda de atendimentos de gabinete",
            "Distribuição de responsáveis por rodízio",
            "Painel da equipe",
            "Relatórios e exportação",
            "Usuários e permissões",
        ],
        "audience": [
            "Igrejas",
            "Ministérios de acolhimento",
            "Comunidades",
            "Organizações com atendimento a pessoas",
        ],
        "benefits": [
            "Retorno rápido a cada visitante",
            "Histórico completo de cada pessoa",
            "Equipe coordenada, sem contatos duplicados",
        ],
        "mockup": {
            "title": "Ficha de acolhimento",
            "primary": "Primeiro contato registrado",
            "rows": ["Cadastro pelo QR Code", "Boas-vindas enviadas", "Atendimento agendado"],
            "tags": ["Pessoas", "WhatsApp", "Agenda"],
        },
    },
    {
        "slug": "cantina-relig",
        "category": "comunidades",
        "contact_choice": "cantina",
        "name": "Cantina Relig",
        "subtitle": "Pedidos, cozinha e estoque da cantina",
        "icon": "CR",
        "accent": "orange",
        "short_description": (
            "Sistema de pedidos para cantina, do cardápio no celular ao painel da cozinha, "
            "com caixa, balcão de retirada e controle de estoque."
        ),
        "problem": (
            "Em dias de evento a cantina forma fila, as comandas em papel se perdem e "
            "ninguém sabe ao certo o que já foi pago, preparado ou entregue."
        ),
        "solution": (
            "A Cantina Relig organiza o pedido em etapas: o cliente escolhe no cardápio, o "
            "caixa confirma o pagamento, a cozinha prepara e o painel avisa quando está pronto."
        ),
        "highlight": "Pedido, pagamento, preparo e retirada no mesmo fluxo.",
        "features": [
            "Cardápio digital para o cliente pedir pelo celular",
            "Pedidos no caixa com confirmação de pagamento",
            "Painel da cozinha",
            "Painel de TV com pedidos em preparo e prontos",
            "Balcão de retirada",
            "Combos com opções de escolha",
            "Consumo no local ou para viagem",
            "Controle de estoque com entradas e saídas",
            "Cadastro de produtos e categorias",
            "Resumo de vendas do dia",
            "Usuários por função",
        ],
        "audience": [
            "Cantinas de igrejas",
            "Eventos e conferências",
            "Lanchonetes",
            "Equipes de voluntários",
        ],
        "benefits": [
            "Filas menores em dias de evento",
            "Cozinha e balcão sincronizados",
            "Estoque e vendas sob controle",
        ],
        "mockup": {
            "title": "Painel da cantina",
            "primary": "Pedido pronto para retirada",
            "rows": ["Pagamento confirmado", "Enviado à cozinha", "Retirado no balcão"],
            "tags": ["Cardápio", "Cozinha", "Estoque"],
        },
    },
    {
        "slug": "pibvp-cuida",
        "category": "comunidades",
        "contact_choice": "presenca-facial",
        "name": "PIBVP Cuida",
        "subtitle": "Presença por reconhecimento facial",
        "icon": "PC",
        "accent": "indigo",
        "short_description": (
            "Sistema que registra a presença nos cultos por reconhecimento facial e mostra "
            "quem está há tempo sem vir, para o acolhimento entrar em contato."
        ),
        "problem": (
            "Em comunidades grandes é difícil perceber quem deixou de frequentar ou quem "
            "está chegando pela primeira vez, e as listas manuais não acompanham o ritmo."
        ),
        "solution": (
            "O PIBVP Cuida lê as câmeras apenas nos horários de culto, marca a presença de "
            "quem foi reconhecido e entrega ao acolhimento a lista de ausentes e de rostos novos."
        ),
        "highlight": "Cuidado com as pessoas a partir de dados de presença.",
        "features": [
            "Presença automática por câmeras",
            "Leitura somente nos horários de culto",
            "Lista de ausentes com atalho para WhatsApp",
            "Identificação de visitantes e rostos novos",
            "Cadastro de pessoas e fotos",
            "Presença manual",
            "Registro dos contatos do acolhimento",
            "Agenda de cultos e cadastro de câmeras",
            "Usuários com permissões por área",
            "Exclusão completa de dados de uma pessoa",
            "Descarte automático de rostos não identificados",
        ],
        "audience": [
            "Igrejas",
            "Ministérios de acolhimento",
            "Comunidades",
            "Organizações com encontros recorrentes",
        ],
        "benefits": [
            "Ausências percebidas a tempo",
            "Visitantes identificados e acolhidos",
            "Acesso restrito por permissão",
        ],
        "mockup": {
            "title": "Presença no culto",
            "primary": "Presenças registradas",
            "rows": ["Culto em andamento", "Visitante a identificar", "Ausente há 21 dias"],
            "tags": ["Presença", "Ausentes", "Visitantes"],
        },
    },
]

SERVICES = [
    {
        "title": "Desenvolvimento de sistemas web",
        "text": "Sistemas administrativos, portais, dashboards, APIs e plataformas empresariais.",
    },
    {
        "title": "Aplicativos para iOS e Android",
        "text": (
            "Aplicativos para iPhone (Apple) e Android, como o app de escalas do Connect PIBVP, "
            "além de soluções para tablets, totens e operações em campo."
        ),
    },
    {
        "title": "Integrações e automações",
        "text": "Integração entre sistemas, APIs, notificações, webhooks e automação de tarefas.",
    },
    {
        "title": "Infraestrutura e implantação",
        "text": "Configuração de servidores, containers, ambientes, proxies, bancos de dados e publicação de aplicações.",
    },
    {
        "title": "Consultoria técnica",
        "text": "Análise de arquitetura, modernização de sistemas, segurança, desempenho e evolução tecnológica.",
    },
]

PROCESS_STEPS = [
    {
        "title": "Entendimento do processo",
        "text": "Conhecemos a rotina, as dificuldades e os objetivos antes de propor qualquer tecnologia.",
    },
    {
        "title": "Levantamento dos requisitos",
        "text": "Organizamos necessidades, regras, usuários e prioridades da solução.",
    },
    {
        "title": "Planejamento da solução",
        "text": "Definimos arquitetura, etapas, integrações e caminhos de implantação.",
    },
    {
        "title": "Desenvolvimento",
        "text": "Construímos telas, fluxos, integrações e estrutura técnica com ciclos de validação.",
    },
    {
        "title": "Validação com o cliente",
        "text": "Ajustamos a solução com base no uso real e nas regras da operação.",
    },
    {
        "title": "Implantação",
        "text": "Publicamos, configuramos ambientes e apoiamos a entrada em operação.",
    },
    {
        "title": "Suporte e evolução",
        "text": "Acompanhamos melhorias, correções e novos recursos conforme o negócio evolui.",
    },
]

DIFFERENTIALS = [
    "Solução adaptada ao processo do cliente",
    "Contato direto durante o desenvolvimento",
    "Experiência com diferentes segmentos",
    "Preocupação com segurança e rastreabilidade",
    "Sistemas preparados para evoluir",
    "Integração com tecnologias já utilizadas pelo cliente",
    "Suporte técnico próximo",
    "Domínio de desenvolvimento e infraestrutura",
]


def get_solution(slug):
    return next((solution for solution in SOLUTIONS if solution["slug"] == slug), None)


def get_site_context():
    return {
        "site": SITE,
        "nav_items": NAV_ITEMS,
        "solutions": SOLUTIONS,
        "solution_categories": SOLUTION_CATEGORIES,
        "services": SERVICES,
        "pillars": PILLARS,
        "process_steps": PROCESS_STEPS,
        "differentials": DIFFERENTIALS,
        "current_year": date.today().year,
    }
