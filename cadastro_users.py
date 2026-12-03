from data_base import connection, cursor
from auth import criar_senha_com_salt, verificar_senha
import sqlite3

class Usuarios:
    def __init__(
            self, 
            nome:str, 
            email:str, 
            senha:str, 
            telefone:str = '', 
            endereco:str = '', 
            cidade:str = ''
            ):
        self.nome = nome
        self._email = email
        self.telefone = telefone
        self._endereco = endereco
        self._cidade = cidade
        self.__salt, self.__senha_hash = criar_senha_com_salt(senha)
        self.carrinho = []
    @property
    def senha(self):
        return '\n--*******--'
    @senha.setter
    def senha(self, nova_senha):
        novo_salt, novo_hash = criar_senha_com_salt(nova_senha)
        cursor.execute('''
            UPDATE usuarios SET salt = ?, senha_hash = ?
            WHERE email = ?  
            ''', (novo_salt, novo_hash, self._email))
        connection.commit()
        self.__salt = novo_salt
        self.__senha_hash = novo_hash
    @classmethod
    def carregando_dado__da_bd(
            cls, 
            nome, 
            email, 
            salt, 
            senha_hash, 
            telefone, 
            endereco, 
            cidade
                            ):
        usuario = cls.__new__(cls)
        usuario.nome = nome
        usuario._email = email
        usuario.__salt = salt
        usuario.__senha_hash = senha_hash
        usuario.telefone = telefone
        usuario._endereco = endereco
        usuario._cidade = cidade
        usuario.carrinho = []
        return usuario
    @classmethod
    def fazer_login(cls, email, senha_digitada):
        cursor.execute('''
            SELECT nome, email, salt, senha_hash, telefone, endereco, cidade
            FROM usuarios WHERE email = ?
            ''', (email,))
        dados = cursor.fetchone()
        if dados and verificar_senha(
            senha_digitada, dados[2], dados[3]
        ):
            usuario = cls.carregando_dado__da_bd(*dados)
            return usuario, f'\nBem-vindo, prezado/a {dados[0]}!'
        return None, '\nE-mail ou senha errada.'
    def inserir_dados_na_tabela(self):
        try:
            cursor.execute('''
                INSERT INTO usuarios (
                nome, email, salt, senha_hash, telefone, endereco, cidade)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', (self.nome, 
                  self._email, 
                  self.__salt, 
                  self.__senha_hash, 
                  self.telefone, 
                  self._endereco, 
                  self._cidade
                  )
                        )
            connection.commit()
            return True, f'\nConta criada com sucesso! Olá, {self.nome}'
        except sqlite3.IntegrityError:
            connection.rollback()
            return False, f'\nEste e-mail já tem uma conta.'
    def adicionar_items_no_carrinho(
            self, 
            item:str, 
            preco:float, 
            estoque: int, 
            detalhes:str = ''):
        produto = {
            'item': item,
            'preco': preco,
            'estoque': estoque,
            'detalhes': detalhes
        }
        self.carrinho.append(produto)
        return f'\n{item} adicionado ao carrinho'
    def mostrar_perfil(self):
        return (
            f'\n{'-=' * 5 } PERFIL DO USUÀRIO {'-=' * 5}\n'
            f'\nNome:     {self.nome}\n'
            f'E-mail:   {self._email}\n'
            f'Telefone: {self.telefone}\n'
            f'Endereço: {self._endereco}\n'
            f'Cidade:   {self._cidade}\n'
        )
    def mostrar_meu_carrinho(self):
        if not self.carrinho:
            return '\nO teu carrinho está vazio'
        resultado = '\nMEUS ITENS NO CARRINHO\n'
        for item in self.carrinho:
            return (
                f'\nMeus intens no carrinho\n'
                f'Item:      {item['item']}\n'
                f'Preço:     {item['preco']}\n'
                f'Estoque:   {item['estoque']}\n'
                f'Detalhes:  {item['detalhes']}\n'
                    )
        return resultado
    
            
        


    
