import sqlite3

def init_db():
    conn = sqlite3.connect("livraria.db")
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS livros (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo TEXT,
            autor TEXT,
            genero TEXT,
            preco REAL,
            estoque INTEGER
        )
    ''')
    
    cursor.execute("DELETE FROM livros")
    livros = [
        ("Cartas de um diabo a seu aprendiz", "C.S. Lewis", "Ficção e Teologia", 120.00, 5),
        ("1984", "George Orwell", "Ficcao Cientifica", 45.90, 10),
        ("Dom Casmurro", "Machado de Assis", "Romance", 35.50, 2),
        ("Memórias do subsolo", "Fiódor Dostoiévski", "Filosofia e literatura", 150.00, 8)
    ]
    cursor.executemany("INSERT INTO livros (titulo, autor, genero, preco, estoque) VALUES (?, ?, ?, ?, ?)", livros)
    
    conn.commit()
    conn.close()

def buscar_livros_no_banco():
    conn = sqlite3.connect("livraria.db")
    cursor = conn.cursor()
    cursor.execute("SELECT titulo, autor, genero, preco, estoque FROM livros")
    resultados = cursor.fetchall()
    conn.close()
    
    contexto = ""
    for livro in resultados:
        contexto += f"Titulo: {livro[0]}, Autor: {livro[1]}, Genero: {livro[2]}, Preco: R${livro[3]:.2f}, Estoque: {livro[4]}\n"
    return contexto