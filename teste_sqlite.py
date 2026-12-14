
import sqlite3

# Cria ou abre o banco de dados local
conexao = sqlite3.connect("teste_ada.db")

cursor = conexao.cursor()

# Cria uma tabela caso ela ainda não exista
cursor.execute("""
    CREATE TABLE IF NOT EXISTS registros (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        descricao TEXT NOT NULL
    )
""")

# Salva um registro
cursor.execute(
    "INSERT INTO registros (descricao) VALUES (?)",
    ("Primeiro registro da ADA",)
)

conexao.commit()

# Recupera os registros
cursor.execute("SELECT * FROM registros")

registros = cursor.fetchall()

for registro in registros:
    print(registro)

conexao.close()
