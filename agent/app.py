"""Exemplo didático de consulta parametrizada no SQLite."""

import sqlite3
from contextlib import closing


def load_demo_users(connection: sqlite3.Connection) -> None:
    """Cria a tabela e insere credenciais fictícias no banco de demonstração."""
    with connection:
        connection.execute(
            "CREATE TABLE users (username TEXT PRIMARY KEY, password TEXT NOT NULL)"
        )
        connection.executemany(
            "INSERT INTO users (username, password) VALUES (?, ?)",
            [("ana", "senha da aula"), ("O'Connor", "outra senha da aula")],
        )


def login(connection: sqlite3.Connection, username: str, password: str) -> bool:
    """Confere o par de credenciais com os valores vinculados à consulta."""
    query = "SELECT 1 FROM users WHERE username = ? AND password = ?"
    row = connection.execute(query, (username, password)).fetchone()
    return row is not None


if __name__ == "__main__":
    with closing(sqlite3.connect(":memory:")) as connection:
        load_demo_users(connection)
        for username, password in (("ana", "senha da aula"), ("ana", "senha errada")):
            result = "acesso permitido" if login(connection, username, password) else "acesso negado"
            print(f"{username}: {result}")
