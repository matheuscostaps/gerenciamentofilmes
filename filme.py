import sqlite3

def iniciar_banco():
    conn = sqlite3.connect("filmes.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS midia (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo TEXT UNIQUE NOT NULL,
            genero TEXT NOT NULL,
            status TEXT CHECK(LOWER(status) IN ('assistido','pendente')) NOT NULL,
            nota REAL
        )
    """)
    conn.commit()
    conn.close()

# CREATE
def inserir_filme(titulo, genero, status, nota):
    conn = sqlite3.connect("filmes.db")
    cursor = conn.cursor()
    print(titulo)
    # Verifica se o título já existe
    cursor.execute("SELECT * FROM midia WHERE titulo = ?", (titulo,))
    if cursor.fetchone():
        print(f"⚠️ O filme '{titulo}' já está cadastrado!")
        conn.close()
        return
    try:
        cursor.execute("INSERT INTO midia (titulo, genero, status, nota) VALUES (?, ?, LOWER(?), ?)",
                       (titulo, genero, status, nota))
        conn.commit()
        print("✅ Filme inserido com sucesso!")
    except sqlite3.IntegrityError as e:
        print(f"⚠️ Erro ao inserir: {e}")
    conn.close()

# READ
def listar_filmes():
    conn = sqlite3.connect("filmes.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM midia")
    filmes = cursor.fetchall()
    conn.close()

    if not filmes:
        print("📭 Nenhum filme cadastrado.")
    else:
        print("\n📋 Lista de Filmes/Séries:")
        for filme in filmes:
            print(f"ID: {filme[0]} | 🎬 {filme[1]} | {filme[2]} | {filme[3]} | ⭐ {filme[4]}")

# UPDATE
def atualizar_titulo(id_filme, novo_titulo):
    conn = sqlite3.connect("filmes.db")
    cursor = conn.cursor()
    cursor.execute("UPDATE midia SET titulo = ? WHERE id = ?", (novo_titulo, id_filme))
    conn.commit()
    conn.close()
    print("✅ Título atualizado com sucesso!")

def atualizar_genero(id_filme, novo_genero):
    conn = sqlite3.connect("filmes.db")
    cursor = conn.cursor()
    cursor.execute("UPDATE midia SET genero = ? WHERE id = ?", (novo_genero, id_filme))
    conn.commit()
    conn.close()
    print("✅ Gênero atualizado com sucesso!")

def atualizar_status(id_filme, novo_status):
    conn = sqlite3.connect("filmes.db")
    cursor = conn.cursor()
    cursor.execute("UPDATE midia SET status = LOWER(?) WHERE id = ?", (novo_status, id_filme))
    conn.commit()
    conn.close()
    print("✅ Status atualizado com sucesso!")

def atualizar_nota(id_filme, nova_nota):
    conn = sqlite3.connect("filmes.db")
    cursor = conn.cursor()
    cursor.execute("UPDATE midia SET nota = ? WHERE id = ?", (nova_nota, id_filme))
    conn.commit()
    conn.close()
    print("✅ Nota atualizada com sucesso!")

# DELETE
def excluir_filme(id_filme):
    conn = sqlite3.connect("filmes.db")
    cursor = conn.cursor()
    cursor.execute("DELETE FROM midia WHERE id = ?", (id_filme,))
    conn.commit()
    conn.close()
    print("❌✅ Filme deletado com sucesso!")
