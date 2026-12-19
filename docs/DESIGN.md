# Design (v0)

O que o sistema faz, o que não faz e a arquitetura-alvo.

## O que faz

1. **Responde dúvidas** sobre produtos e regras com base em documentos, **citando a fonte**.
2. **Executa ações simples** com segurança: saldo, extrato, bloqueio de cartão e
   contestação de Pix.
3. **Encaminha para um humano** o que exige decisão.

## O que não faz

- **Não usa dados reais de clientes** (LGPD). Os dados de clientes e transações são
  gerados. A única fonte real são as normas públicas do Banco Central.
- **Não decide sozinho ações sensíveis.** A contestação de Pix, por exemplo, depende
  da aprovação de um analista.
- **Não é um banco real.** O Banco Jabuti é fictício, e o assistente não se conecta a
  sistemas bancários reais.

## Arquitetura-alvo

```mermaid
flowchart LR
    U[Cliente] --> W[App web<br/>FastAPI]
    AN[Analista] --> W
    W --> G[Agente<br/>LangGraph]

    G --> GR[Guardrails]
    G --> R[RAG<br/>pgvector + busca textual]
    G --> T[Ferramentas<br/>saldo, Pix, cartão]
    G --> L[LLM<br/>Groq ou Ollama]

    R --> DB[(PostgreSQL)]
    T --> DB
    G -. traces .-> LF[Langfuse]
    W --> DB
```

- **FastAPI** expõe os endpoints JSON que chamam o agente e também serve o frontend:
  o web chat do cliente e o painel do analista, feitos com HTML, CSS e JavaScript
  puros, sem framework de frontend. As páginas só conversam com o backend pelos
  endpoints JSON.
- **LangGraph** orquestra o agente, que usa quatro componentes:
  - **Guardrails**: barram entradas e saídas indevidas, como prompt injection e dados pessoais.
  - **RAG**: busca nos documentos com pgvector (busca semântica) combinada com busca textual.
  - **Ferramentas**: as ações bancárias (saldo, Pix, cartão).
  - **LLM**: o modelo que gera as respostas.
- **PostgreSQL** guarda os dados.
- **Langfuse** recebe os traces de cada conversa.
- **Painel do analista** (página estática servida pelo FastAPI): onde as ações
  sensíveis são aprovadas ou recusadas.

## Estrutura do código

O repositório é um monorepo com um único pacote Python gerenciado pelo uv. O backend
é separado por componente da arquitetura, e o frontend fica isolado em `web/`.

```
src/assistente_bancario_ia/
├── main.py          # cria o app FastAPI
├── api/             # rotas FastAPI (endpoints JSON)
├── agent/           # grafo do LangGraph e guardrails
├── rag/             # busca nos documentos (pgvector + busca textual)
├── tools/           # saldo, extrato, Pix, cartão
├── llm/             # clientes Groq e Ollama
├── db/              # conexão e modelos do PostgreSQL
└── web/             # frontend: arquivos estáticos
    ├── index.html   # web chat do cliente
    ├── painel.html  # painel do analista
    ├── css/
    └── js/
```

As pastas são criadas conforme as etapas do roadmap avançam: as etapas 1 a 4 rodam
no terminal e usam só `llm/`, `agent/`, `rag/`, `tools/` e `db/`. As pastas `api/`
e `web/` entram na etapa 5.

## Stack e infraestrutura

| Área                | Tecnologias                                                                                        |
| ------------------- | -------------------------------------------------------------------------------------------------- |
| Linguagem e projeto | Python, uv, Pydantic                                                                               |
| IA                  | LangChain, LangGraph                                                                               |
| Web                 | FastAPI (backend), HTML, CSS e JavaScript puros (frontend)                                         |
| Dados               | PostgreSQL com pgvector                                                                            |
| Observabilidade     | Langfuse                                                                                           |
| Infra               | Docker, GitHub Actions                                                                             |
| Nuvem               | Azure Container Apps e Azure Database for PostgreSQL (Flexible Server). Alternativa: GCP Cloud Run |

## Modelo de linguagem

| Papel                        | Provedor                              | Modelo                |
| ---------------------------- | ------------------------------------- | --------------------- |
| Principal                    | [Groq](https://console.groq.com/)     | `openai/gpt-oss-120b` |
| Fallback, lotes e embeddings | [Ollama](https://ollama.com/) (local) | a definir             |

A chave da Groq fica na variável de ambiente `GROQ_API_KEY`.

### Limites do plano gratuito da Groq

| Recurso     | Por minuto | Por dia |
| ----------- | ---------- | ------- |
| Requisições | 10         | 100     |
| Tokens      | 8K         | 200K    |

Cada mensagem do usuário pode gerar mais de uma chamada ao modelo (por exemplo, uma
para classificar a intenção e outra para responder). Por isso, 100 requisições por
dia significam bem menos de 100 conversas, e o Ollama assume quando o limite acaba.

## Dados

Cinco conjuntos, cada um ligado a uma etapa do [roadmap](../README.md#roadmap):

| Conjunto                     | Origem                   | Usado em                                               |
| ---------------------------- | ------------------------ | ------------------------------------------------------ |
| Mensagens de clientes        | Fictícias                | Etapa 1: classificação de intenção e extração de dados |
| Normas do BCB                | Públicas (Banco Central) | Etapa 2: RAG                                           |
| Documentos do Banco Jabuti   | Escritos para o projeto  | Etapa 2: RAG                                           |
| Dados transacionais          | Gerados com Faker        | Etapa 4: ferramentas dos agentes                       |
| Datasets de avaliação        | Montados para o projeto  | Etapa 3: avaliação no CI                               |
