"""Versão corrigida: consulta parametrizada e senha com hash."""
import hashlib
import hmac
import os
import sqlite3
from getpass import getpass

ITERACOES = 600_000


def gerar_hash(senha, salt):
    return hashlib.pbkdf2_hmac("sha256", senha.encode(), salt, ITERACOES)


def criar_banco():
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE usuarios (nome TEXT PRIMARY KEY, salt BLOB, hash BLOB)")
    salt = os.urandom(16)
    db.execute(
        "INSERT INTO usuarios VALUES (?, ?, ?)",
        ("admin", salt, gerar_hash("senha-de-laboratorio", salt)),
    )
    return db


def login(db, nome, senha):
    # O "?" envia o valor separado do comando: a entrada nunca vira SQL.
    linha = db.execute(
        "SELECT salt, hash FROM usuarios WHERE nome = ?", (nome,)
    ).fetchone()
    if linha is None:
        return False
    salt, esperado = linha
    return hmac.compare_digest(gerar_hash(senha, salt), esperado)


if __name__ == "__main__":
    ok = login(criar_banco(), input("Usuário: "), getpass("Senha: "))
    print("Acesso liberado" if ok else "Acesso negado")
