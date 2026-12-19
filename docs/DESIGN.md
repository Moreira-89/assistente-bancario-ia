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
    U[Cliente] --> W[App web<br/>Flask]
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

- **Flask** é o backend e o frontend num só framework: serve o web chat do cliente
  e o painel do analista, e chama o agente.
- **LangGraph** orquestra o agente, que usa quatro componentes:
  - **Guardrails**: barram entradas e saídas indevidas, como prompt injection e dados pessoais.
  - **RAG**: busca nos documentos com pgvector (busca semântica) combinada com busca textual.
  - **Ferramentas**: as ações bancárias (saldo, Pix, cartão).
  - **LLM**: o modelo que gera as respostas.
- **PostgreSQL** guarda os dados.
- **Langfuse** recebe os traces de cada conversa.
- **Painel do analista** (página do app Flask): onde as ações sensíveis são aprovadas
  ou recusadas.

## Stack e infraestrutura

| Área                | Tecnologias                                                                                        |
| ------------------- | -------------------------------------------------------------------------------------------------- |
| Linguagem e projeto | Python, uv, Pydantic                                                                               |
| IA                  | LangChain, LangGraph                                                                               |
| Web                 | Flask                                                                                              |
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
