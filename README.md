# Assistente Bancário com IA

> 🚧 Projeto em desenvolvimento

Um assistente de atendimento para um **banco fictício**, feito para estudar
Engenharia de IA na prática: respostas baseadas em documentos, chamada de ações
com segurança e o momento certo de passar a conversa para um humano.

## O problema

A central de atendimento de um banco recebe milhares de mensagens por dia, e elas
são de tipos bem diferentes:

- **Dúvidas** sobre produtos e regras: "Qual o limite do Pix à noite?"
- **Pedidos de ação**: bloquear um cartão, contestar um Pix
- **Reclamações**

Responder tudo com uma pessoa é caro e lento. Responder tudo com uma IA é
arriscado: ela pode inventar regras ou executar uma ação que não deveria.

## O que o assistente faz

| Tipo de mensagem | Como o assistente trata |
|---|---|
| Dúvida | Responde com base nos documentos do banco e **cita a fonte** |
| Ação simples | Executa com **segurança** (confirma antes, valida os dados) |
| Caso que exige decisão | **Encaminha para um atendente humano** |

## Tecnologias

- **Python 3.14**
- **[uv](https://docs.astral.sh/uv/)** para gerenciar o projeto e as dependências
- **[Groq](https://groq.com/)** com o modelo `openai/gpt-oss-120b`
- **Interface web** para conversar com o assistente
- **pre-commit + [Gitleaks](https://github.com/gitleaks/gitleaks)** para impedir
  que chaves de API sejam commitadas

As decisões técnicas e os limites do modelo estão em [docs/design.md](docs/design.md).

## Como rodar

Pré-requisitos: [uv](https://docs.astral.sh/uv/getting-started/installation/)
instalado e uma chave de API da [Groq](https://console.groq.com/keys).

```bash
# 1. Clonar o repositório
git clone https://github.com/Moreira-89/assistente-bancario-ia.git
cd assistente-bancario-ia

# 2. Instalar as dependências (cria o .venv)
uv sync

# 3. Ativar o hook do Gitleaks
uv run pre-commit install

# 4. Configurar a chave da Groq
cp .env.example .env
# edite o .env e coloque sua chave em GROQ_API_KEY
```

## Licença

[MIT](LICENSE)
