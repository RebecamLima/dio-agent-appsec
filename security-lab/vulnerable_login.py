# security-lab/vulnerable_login.py
# LABORATÓRIO — VULNERÁVEL DE PROPÓSITO.
# Não use em produção, não exponha à internet e não use com dados reais.
#
# Demonstra uma falha de SQL injection no login (CWE-89): a entrada do
# usuário é concatenada diretamente na consulta, então pode deixar de ser
# dado e passar a ser parte da instrução SQL. O objetivo é entender o
# problema, não distribuir um exploit pronto.
import sqlite3

LAB_USER = "admin"
LAB_PASSWORD = "senha123"  # credencial fictícia de laboratório


def login(username: str, password: str):
    conn = sqlite3.connect(":memory:")
    try:
        conn.execute("CREATE TABLE IF NOT EXISTS users (username TEXT, password TEXT)")
        conn.execute("INSERT INTO users VALUES (?, ?)", (LAB_USER, LAB_PASSWORD))

        # VULNERÁVEL: concatenação de entrada em SQL (CWE-89).
        query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
        return conn.execute(query).fetchone()
    finally:
        conn.close()


if __name__ == "__main__":
    print("credenciais válidas:   ", login(LAB_USER, LAB_PASSWORD))
    print("credenciais inválidas: ", login(LAB_USER, "senha-errada"))
    print(
        "Lembrete: este arquivo é intencionalmente inseguro. "
        "Não o use com dados reais nem o exponha à internet."
    )