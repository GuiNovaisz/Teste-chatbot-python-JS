from fastapi.testclient import TestClient
from main import app
from database import buscar_livros_no_banco

client = TestClient(app)

def test_banco_de_dados_retorna_texto():
    resultado = buscar_livros_no_banco()

    assert isinstance(resultado, str)
    
    assert len(resultado) > 0


def test_rota_de_chat_responde_com_sucesso():
    pergunta_falsa = {"pergunta": "Qual o preço do livro 1984?"}
    
    resposta = client.post("/chat", json=pergunta_falsa)
    
    #Código HTTP 200 = Joia
    assert resposta.status_code == 200
    
    dados_retornados = resposta.json()
    assert "resposta" in dados_retornados