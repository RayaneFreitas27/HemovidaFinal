import sqlite3

# conexao = sqlite3.connect("Hemovida.db")
# cursor = conexao.cursor()
# cursor.execute('''CREATE TABLE usuario (
#     id INTEGER PRIMARY KEY AUTOINCREMENT,
#     nome_usuario TEXT NOT NULL,
#     data_nascimento date NOT NULL,
#     sexo TEXT NOT NULL,
#     cpf TEXT NOT NULL,
#     telefone TEXT NOT NULL,
#     endereco TEXT NOT NULL,
#     tipo_sanguineo TEXT NOT NULL,
#     historico_de_doacoes TEXT NOT NULL
# );''')

conexao = sqlite3.connect("Hemovida.db")
cursor = conexao.cursor()
cursor.execute('''CREATE TABLE agendar (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome_usuario TEXT NOT NULL,
    hemocentro TEXT NOT NULL,
    data_agendamento date NOT NULL,
    horario TEXT NOT NULL
);''')