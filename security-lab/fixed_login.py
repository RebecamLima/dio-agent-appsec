# security-lab/fixed_login.py
# Versão corrigida do laboratório: consulta parametrizada e hash scrypt.
# Use apenas em ambiente de teste; não é um sistema de autenticação completo.
import hashlib
import hmac
import os
import secrets
import sqlite3

# Parâmetros de laboratório. Em produção, ajuste conforme as orientações
# atuais de password hashing (por exemplo, OWASP) e teste o custo no hardware.
_SCRYPT_N = 2**14
_SCRYPT_R = 8
_SCRYPT_P = 1
_DK_LEN = 32

_SCHEMA = """
CREATE TABLE IF NOT EXISTS users (
    username TEXT PRIMARY KEY,
    password_hash TEXT NOT NULL
);
"""


def _hash_password(password: str) -> str:
    salt = os.urandom(16)
    digest = hashlib.scrypt(
        password.encode("utf-8"),
        salt=salt,
        n=_SCRYPT_N,
        r=_SCRYPT_R,
        p=_SCRYPT_P,
        dklen=_DK_LEN,
    )
    return f"scrypt${salt.hex()}${digest.hex()}"


def _verify_password(password: str, stored: str) -> bool:
    try:
        algorithm, salt_hex, expected_hex = stored.split("$")
        if algorithm != "scrypt":
            return False
        actual = hashlib.scrypt(
            password.encode("utf-8"),
            salt=bytes.fromhex(salt_hex),
            n=_SCRYPT_N,
            r=_SCRYPT_R,
            p=_SCRYPT_P,
            dklen=_DK_LEN,
        )
        return hmac.compare_digest(actual, bytes.fromhex(expected_hex))
    except (ValueError, TypeError):
        return False


# Hash descartável, usado para equalizar o tempo de resposta quando o
# usuário não existe (evita enumeração de usuários por timing).
_DUMMY_HASH = _hash_password(secrets.token_urlsafe(32))


class Auth:
    def __init__(self, admin_password: str):
        if not admin_password:
            raise ValueError("admin_password não pode ser vazio")
        self.conn = sqlite3.connect(":memory:")
        self.conn.execute(_SCHEMA)
        self.conn.execute(
            "INSERT INTO users (username, password_hash) VALUES (?, ?)",
            ("admin", _hash_password(admin_password)),
        )
        self.conn.commit()

    def login(self, username: str, password: str) -> bool:
        if not isinstance(username, str) or not isinstance(password, str):
            return False

        # A consulta é parametrizada: o valor nunca é interpretado como SQL.
        row = self.conn.execute(
            "SELECT password_hash FROM users WHERE username = ?",
            (username,),
        ).fetchone()

        if row is None:
            _verify_password(password, _DUMMY_HASH)
            return False

        return _verify_password(password, row[0])

    def close(self) -> None:
        self.conn.close()


if __name__ == "__main__":
    admin_password = os.environ.get("LAB_ADMIN_PASSWORD")
    if not admin_password:
        raise SystemExit("Defina LAB_ADMIN_PASSWORD antes de executar.")

    auth = Auth(admin_password)
    try:
        print("login válido:       ", auth.login("admin", admin_password))
        print("senha errada:       ", auth.login("admin", "errada"))
        print("usuário inexistente:", auth.login("nao-existe", admin_password))
    finally:
        auth.close()