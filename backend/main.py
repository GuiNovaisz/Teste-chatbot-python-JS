import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import google.generativeai as genai
from dotenv import load_dotenv
from database import init_db, buscar_livros_no_banco

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
if api_key:
    genai.configure(api_key=api_key)
else:
    print("Alerta: chave nao encontrada")

model = genai.GenerativeModel('gemini-3.5-flash')
app = FastAPI(title="Chatbot Livraria")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

init_db()

class UserQuery(BaseModel):
    pergunta: str

@app.post("/chat")
def chat_com_bot(query: UserQuery):
    try:
        contexto_livros = buscar_livros_no_banco()

        prompt = f"""
        Você é um assistente virtual de uma loja de livros.
        Baseie-se SOMENTE nos livros disponíveis no contexto abaixo.
        Se a resposta não estiver no contexto, diga que não temos essa informação.
        
        Contexto:
        {contexto_livros}
        
        Pergunta: {query.pergunta}
        """

        response = model.generate_content(prompt)
        return{"resposta": response.text}
    except Exception as e:
        return{"resposta": f"Erro na api: {str(e)}"}
    

@app.get("/testar-api")
def testar_api():
    try:
        modelos = [m.name for m in genai.list_models() if 'generateContent' in m.supported_generation_methods]
        return {"modelos_disponiveis": modelos}
    except Exception as e:
        return {"erro": str(e)}
