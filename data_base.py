import sqlite3
from pathlib import Path

ROOT_DIR = Path(__file__).parent
NAME_FILE = 'db_e_commerce.sqlite3'
DB_FILE = ROOT_DIR / NAME_FILE
connection = sqlite3.connect(DB_FILE)
connection.execute('PRAGMA foreign_keys = ON ')
cursor = connection.cursor()
def criar_tabelas():
    cursor.execute('''
                CREATE TABLE IF NOT EXISTS usuarios (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL,
                salt TEXT NOT NULL,
                senha_hash TEXT NOT NULL,
                telefone TEXT,
                endereco TEXT,
                cidade TEXT,
                criado_em TEXT DEFAULT CURRENT_TIMESTAMP
                )
        ''')
    cursor.execute('''
            CREATE TABLE IF NOT EXISTS produtos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                preco REAL NOT NULL,
                data_criado TEXT DEFAULT CURRENT_TIMESTAMP
                )
        ''')
    cursor.execute('''
                CREATE TABLE IF NOT EXISTS pedidos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                usuario_id INTEGER NOT NULL,
                data TEXT DEFAULT CURRENT_TIMESTAMP,

                FOREIGN KEY (usuario_id)
                    REFERENCES usuarios(id)
                    ON DELETE RESTRICT
                )
            ''')
    cursor.execute('''
                CREATE TABLE IF NOT EXISTS itens_pedidos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                pedido_id INTEGER NOT NULL,
                produto_id INTEGER NOT NULL,
                data_realizada TEXT DEFAULT CURRENT_TIMESTAMP,

                FOREIGN KEY (pedido_id)
                    REFERENCES pedidos(id)
                    ON DELETE CASCADE,
                FOREIGN KEY (produto_id)
                    REFERENCES produtos(id)
                    ON DELETE RESTRICT
                )
            ''')
    
    connection.commit()
