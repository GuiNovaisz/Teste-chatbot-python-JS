Chatbot da Livraria (RAG com Gemini)

Teste técnico que implementa um assistente virtual para uma loja de livros. Chatbot com arquitetura fullstack; i.a: Gemini; banco de dados SQL local (lite) através de um fluxo simples RAG.

Backend: Python, FastAPI, SQLite, Pytest;
Frontend: JavaScript, React, Vite, Axios, React-Markdown
IA: Google Gemini API (Gemini-3.5-flash).

Como rodar o projeto localmente:

### 1. Configurando o Backend (Python)
Abra um terminal na pasta raiz do projeto:

1. Crie e ative um ambiente virtual:
   ```bash
   python -m venv venv
   # No Windows: venv\Scripts\activate
   # No Mac/Linux: source venv/bin/activate
   ```
2. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```
3. Crie um arquivo `.env` na raiz do projeto e adicione sua chave de API:
   ```env
   GEMINI_API_KEY=sua_chave_aqui
   ```
4. Inicie o servidor backend:
   ```bash
   uvicorn main:app --reload
   ```
   (O backend ficará disponível em `http://localhost:8000`)

### 2. Configurando o Frontend (React)
Abra um **novo terminal** e acesse a pasta do frontend:

1. Entre no diretório:
   ```bash
   cd frontend
   ```
2. Instale as dependências:
   ```bash
   npm install
   ```
3. Inicie o servidor de desenvolvimento:
   ```bash
   npm run dev
   ```
   (A interface ficará disponível em `http://localhost:5173`)

### 3. Rodando os Testes Automatizados
Para testar a estabilidade das funções e da API, abra o terminal na pasta raiz (com o ambiente virtual ativo) e execute:
```bash
pytest test_main.py
```

**SE CONSTAR ERROS RELACIONADOS A EXPIRAÇÃO DE CHAVE (429), SERÁ NECESSÁRIO CRIAR UMA OU UTILIZAR UMA EXISTENTE E CREDITADA PARA USO DA IA**
https://aistudio.google.com/u/1/api-keys
