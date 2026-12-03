import hashlib
import os
import hmac

def criar_senha_com_salt(senha):
    salt = os.urandom(16)
    senha_hash = hashlib.pbkdf2_hmac('sha256', senha.encode(), salt, 1_00_000)
    return salt.hex(), senha_hash.hex()
def verificar_senha(senha_digitada, salt_guardado, hash_guardao):
    salt = bytes.fromhex(salt_guardado)
    novo_hash = hashlib.pbkdf2_hmac('sha256', senha_digitada.encode(), salt, 1_00_000)
    return hmac.compare_digest(novo_hash.hex(), hash_guardao)
