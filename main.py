# import sqlite3

# # 1) Criar banco de dados
# banco = sqlite3.connect("escola.db")
# cursor = banco.cursor()

# # 2) Criar tabela alunos
# cursor.execute("""
# CREATE TABLE IF NOT EXISTS alunos (
# id INTEGER PRIMARY KEY AUTOINCREMENT,
# nome TEXT,
# idade INTEGER,
# email TEXT
# )
# """)

# # 3) Inserir registros
# cursor.execute("INSERT INTO alunos (nome, idade, email) VALUES (?, ?, ?)", ('Procopio', 17, 'procopio@gmail.com'))
# cursor.execute("INSERT INTO alunos (nome, idade, email) VALUES (?, ?, ?)", ('Vitor', 18, 'vitinho@gmail.com'))
# cursor.execute("INSERT INTO alunos (nome, idade, email) VALUES (?, ?, ?)", ('Nascimento', 19, 'nascimento@gmail.com'))
# banco.commit()

# # 4) Listar todos
# cursor.execute("SELECT * FROM alunos")
# print(cursor.fetchall())

# # 5) Buscar por ID
# cursor.execute("SELECT * FROM alunos WHERE id = 3")
# print(cursor.fetchall())

# # 6) Atualizar registros
# cursor.execute("UPDATE alunos SET nome = 'Ricardo' WHERE id = 3")
# banco.commit()
# cursor.execute("SELECT * FROM alunos WHERE id = 3")
# print(cursor.fetchall())

# # 7) Deletar registros
# cursor.execute("DELETE FROM alunos WHERE id = 3")
# banco.commit()
# cursor.execute("SELECT * FROM alunos")
# print(cursor.fetchall())
# ''
# banco.close()
