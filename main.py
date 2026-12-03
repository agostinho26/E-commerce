from cadastro_users import Usuarios
from data_base import criar_tables
from pwinput import pwinput
import os

criar_tables()

def menu_para_tela():
    menu = {
        '\n1': 'Criar Conta\n',
        '2': 'Fazer login\n',
        '0': 'Sair\n'
    }
    print(f'\n{'-=' * 5 } MENU PRINCIPAL {'=-' * 5}')
    for chave, valor in menu.items():
        print(f'{chave} -> {valor}')  
def main():
    while True: 
        os.system('clear')
        menu_para_tela()
        opcao = input('\nEscolhe uma opção acima: ')
        if opcao == '0':
            print('\nSaindo do sistema...')
            break
        elif opcao == '1':
            nome = input('\nNome: ')
            email = input('\nEmail: ')
            telefone = input('\nTelefone: ')
            endereco = input('\nEndereço: ')
            cidade = input('\nCidade: ')
            senha = input('\nSenha: ')
            usuario_novo = Usuarios(nome, email, senha, telefone, endereco, cidade)
            sucesso, mensagem = usuario_novo.inserir_dados_na_tabela()
            print(mensagem)
   
        elif opcao == '2':
            email = input('\nEmail: ')
            senha = pwinput('\nSenha: ')
            usuario, mensagem = Usuarios.fazer_login(email, senha)
            print(mensagem)
            if usuario is not None:
                print(usuario.mostrar_perfil())    
            continue






if __name__ == '__main__':
    main()


