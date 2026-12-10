"""Laboratorio local e intencionalmente vulneravel para estudo defensivo.

Usa somente SQLite em memoria e registros ficticios. Nao inicia servidor,
nao acessa a rede e nao deve ser conectado a dados reais.
"""

import sqlite3


def buscar_usuario(connection, username):
    query = "SELECT username, role FROM users WHERE username = ?"
    return connection.execute(query, (username,)).fetchall()


def criar_banco_de_exemplo():
    connection = sqlite3.connect(":memory:")
    connection.execute(
        "CREATE TABLE users (username TEXT NOT NULL, role TEXT NOT NULL)"
    )
    connection.executemany(
        "INSERT INTO users (username, role) VALUES (?, ?)",
        [("ana", "estudante"), ("bruno", "instrutor")],
    )
    return connection


def main():
    print("Laboratorio local: SQLite em memoria e dados ficticios.")
    username = input("Usuario para pesquisar (exemplo: ana): ")
    connection = criar_banco_de_exemplo()

    print("\nConsulta parametrizada:")
    print(buscar_usuario(connection, username))

    print(
        "\nA entrada e passada como parametro, sem alterar a estrutura "
        "da instrucao SQL."
    )
    connection.close()


if __name__ == "__main__":
    main()
