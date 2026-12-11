import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).with_name("funcionarios.db")


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS funcionarios (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                registro TEXT NOT NULL UNIQUE,
                nome TEXT NOT NULL,
                cargo TEXT NOT NULL,
                setor TEXT NOT NULL,
                data_nascimento TEXT NOT NULL
            )
        """)

        seed = [
            ("1001", "Lucas Almeida", "Analista de Dados", "TI", "2001-04-18"),
            ("1002", "Mariana Costa", "Técnica de Qualidade", "Operações", "1998-11-02"),
            ("1003", "Rafael Souza", "Desenvolvedor Backend", "Engenharia", "2003-07-25"),
        ]

        conn.executemany("""
            INSERT OR IGNORE INTO funcionarios (registro, nome, cargo, setor, data_nascimento)
            VALUES (?, ?, ?, ?, ?)
        """, seed)
        conn.commit()


def validar_funcionario(registro: str, data_nascimento: str):
    with get_connection() as conn:
        cursor = conn.execute("""
            SELECT registro, nome, cargo, setor, data_nascimento
            FROM funcionarios
            WHERE registro = ? AND data_nascimento = ?
        """, (registro.strip(), data_nascimento.strip()))
        row = cursor.fetchone()
        return dict(row) if row else None