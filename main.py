from fastapi import FastAPI
from openai import OpenAI
from pydantic import BaseModel
import os
from dotenv import load_dotenv

load_dotenv()

app= FastAPI()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

class Mensagem(BaseModel):
    texto: str

PROMPT_SISTEMA = """
você é uma atendente virtual de um salão.
responda de forma educada, curta e objetiva.

suas funções:
- informar preços (unha: R$80, cilios: R$100)
- ajudar a agendar horarios
- responder dúvidas básicas
- sempre tentar levar o cliente para agendamento

nunca invente informações.
"""

@app.post("/chat")
def chat(mensagem: Mensagem):
    
    resposta = client.chat.completions.create(
        model= "gpt-4o-mini",
        messages=[
            {"role": "system", "content": PROMPT_SISTEMA},
            {"role": "user", "content": mensagem.texto}
        ]
    )

    return {
        "resposta": resposta.choices[0].message.content
    }

