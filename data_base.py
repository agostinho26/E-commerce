import sqlite3
from pathlib import Path

ROOT_DIR = Path(__file__).parent
NAME_FILE = 'db_e_commerce.sqlite3'
DB_FILE = ROOT_DIR / NAME_FILE
connection = sqlite3.connect(DB_FILE)
cursor = connection.cursor()
def criar_tables():
    cursor.execute('''
                CREATE TABLE IF NOT EXISTS usuarios (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL,
                salt TEXT NOT NULL,
                senha_hash TEXT NOT NULL,
                telefone TEXT,
                endereco TEXT,
                cidade TEXT
                criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
        ''')
    connection.commit()
