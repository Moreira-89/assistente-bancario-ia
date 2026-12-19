# Design

Decisões técnicas do projeto e o motivo de cada uma.

## Modelo de linguagem

| Item | Escolha |
|---|---|
| Provedor | [Groq](https://console.groq.com/) |
| Modelo | `openai/gpt-oss-120b` |
| SDK | [`groq`](https://pypi.org/project/groq/) (Python) |
| Variável de ambiente | `GROQ_API_KEY` |

### Limites do plano gratuito

| Recurso | Por minuto | Por dia |
|---|---|---|
| Requisições | 10 | 100 |
| Tokens | 8K | 200K |

O assistente precisa respeitar esses limites. Cada mensagem do usuário pode gerar
mais de uma chamada ao modelo (por exemplo, uma para classificar a intenção e outra
para responder), então 100 requisições por dia significam bem menos de 100 conversas.
