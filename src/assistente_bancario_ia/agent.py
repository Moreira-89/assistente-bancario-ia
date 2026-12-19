import os

from dotenv import load_dotenv

load_dotenv()

from groq import Groq

client = Groq(
    api_key=os.environ.get("GROQ_API_KEY"),
)

chat_completion = client.chat.completions.create(
    messages=[
        {
            "role": "user",
            "content": "Olá, você é um assistente bancário virtual. Por favor, responda às perguntas dos clientes de forma clara e concisa.",
        }
    ],
    model="openai/gpt-oss-120b",
)

print(chat_completion.choices[0].message.content)
