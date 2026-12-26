import sqlite3
from contextlib import closing

def fazer_login(usuario, senha):
    if not isinstance(usuario, str) or not isinstance(senha, str):
        return "Acesso Negado."

    with closing(sqlite3.connect("banco_de_dados.db")) as conexao:
        with conexao:
              cursor = conexao.execute(
                "SELECT 1 FROM usuarios "
                "WHERE username = ? AND password = ? LIMIT 1",
                (usuario, senha),
            )
        resultado = cursor.fetchone()

    return "Acesso Permitido!" if resultado else "Acesso Negado."