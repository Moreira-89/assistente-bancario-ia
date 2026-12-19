# Assistente Bancário com IA

> 🚧 Projeto em desenvolvimento

Um assistente de atendimento para o **Banco Jabuti**, um banco fictício, construído por etapas para
estudar Engenharia de IA na prática.

## O problema

A central de atendimento de um banco recebe milhares de mensagens por dia, de três
tipos: **dúvidas** sobre produtos e regras, **pedidos de ação** (bloquear cartão,
contestar um Pix) e **reclamações**. O assistente responde as dúvidas com base em
documentos e cita a fonte, executa ações simples com segurança e encaminha para um
humano o que exige decisão.

## Resultado esperado

Uma pessoa abre um link e pergunta qual é o prazo de devolução de um Pix. A resposta
**cita a norma do Banco Central** que trata do assunto.

Depois, ela pede para contestar um Pix. O assistente não decide sozinho: o pedido
fica **aguardando a aprovação de um analista** num painel.

Um segundo painel mostra a **qualidade, o custo e a latência** de cada conversa.

## Roadmap

| Etapa | O que entra | Formato |
|---|---|---|
| 1 | **Fundamentos de LLM**: intenção, extração de dados, streaming, modelo por API e local | Terminal |
| 2 | **RAG** sobre as normas do BCB e os documentos do banco, com citação da fonte | Terminal |
| 3 | **Avaliação** no CI e rastreamento das conversas com Langfuse | Terminal |
| 4 | **Agentes**: saldo, extrato, bloqueio de cartão e contestação de Pix com aprovação humana | Terminal |
| 5 | **Produto**: API em FastAPI, web chat em Streamlit, painel do analista, Docker, CI/CD e deploy no Azure | Web |
| 6 | **Segurança e custos**: prompt injection, proteção de dados pessoais (LGPD), cache e roteamento de modelos | Web |
| 7–9 | **Avançado**: servidor MCP, integração entre agentes (A2A) e fine-tuning com LoRA de um classificador de intenção | — |

O que o sistema faz e não faz, a arquitetura-alvo, a stack e os dados estão em
[docs/DESIGN.md](docs/DESIGN.md).

## Como rodar

Pré-requisitos: [uv](https://docs.astral.sh/uv/getting-started/installation/)
instalado e uma chave de API da [Groq](https://console.groq.com/keys).

```bash
# 1. Clonar o repositório
git clone https://github.com/Moreira-89/assistente-bancario-ia.git
cd assistente-bancario-ia

# 2. Instalar as dependências (cria o .venv)
uv sync

# 3. Ativar o pre-commit (veja a seção abaixo)
uv run pre-commit install

# 4. Configurar a chave da Groq
cp .env.example .env
# edite o .env e coloque sua chave em GROQ_API_KEY
```

### Pre-commit com Gitleaks

O projeto usa o [pre-commit](https://pre-commit.com/) para rodar o
[Gitleaks](https://github.com/gitleaks/gitleaks) antes de cada commit. Se houver uma
chave de API ou senha nos arquivos, **o commit é bloqueado**.

O `uv sync` já instala o pre-commit, mas o hook do Git não vem junto com o clone.
Por isso, depois de clonar, é preciso ativá-lo **uma vez**:

```bash
uv run pre-commit install
```

A partir daí ele roda sozinho a cada `git commit`. Para verificar o projeto inteiro
manualmente:

```bash
uv run pre-commit run --all-files
```

## Licença

[MIT](LICENSE)
