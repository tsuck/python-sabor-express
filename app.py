import os

restaurantes = [{'nome': 'Bom Sabor', 'tipo': 'caseira', 'status': True},
                {'nome': 'Dona Benta', 'tipo': 'nordestina', 'status': True},
                {'nome': 'Japan Food', 'tipo': 'japonesa', 'status': False}]

def exibir_nome_do_programa():
    print("""
░██████╗░█████╗░██████╗░░█████╗░██████╗░  ███████╗██╗░░██╗██████╗░██████╗░███████╗░██████╗░██████╗
██╔════╝██╔══██╗██╔══██╗██╔══██╗██╔══██╗  ██╔════╝╚██╗██╔╝██╔══██╗██╔══██╗██╔════╝██╔════╝██╔════╝
╚█████╗░███████║██████╦╝██║░░██║██████╔╝  █████╗░░░╚███╔╝░██████╔╝██████╔╝█████╗░░╚█████╗░╚█████╗░
░╚═══██╗██╔══██║██╔══██╗██║░░██║██╔══██╗  ██╔══╝░░░██╔██╗░██╔═══╝░██╔══██╗██╔══╝░░░╚═══██╗░╚═══██╗
██████╔╝██║░░██║██████╦╝╚█████╔╝██║░░██║  ███████╗██╔╝╚██╗██║░░░░░██║░░██║███████╗██████╔╝██████╔╝
╚═════╝░╚═╝░░╚═╝╚═════╝░░╚════╝░╚═╝░░╚═╝  ╚══════╝╚═╝░░╚═╝╚═╝░░░░░╚═╝░░╚═╝╚══════╝╚═════╝░╚═════╝░  
""")

def exibir_opcoes():
    '''Opcoes exibida no menu'''
    print('1. Cadastrar restaurante')
    print('2. Listar restaurantes')
    print('3. Ativar restaurante')
    print('4. Sair\n')

def finalizar_app():
    '''Finalizer o programa'''
    exibir_subtirulo('Finalizando o app')

def voltar_menu():
    '''Funcao para voltar ao menu incial'''
    input('\nprecione ENTER para voltar ao menu ')
    main()


def opcao_invalida():
    ''' Caso o usuario digite algo invalido, aparecera essa mensagem'''
    print('\nOpção inválida, tente novamente')
    voltar_menu()

def exibir_subtirulo(texto):
    '''funcao para exibir o subtitulo dos menus '''
    os.system('clear')
    linha = '*' * (len(texto))
    print(linha)
    print(texto)
    print(linha)
    print()


def cadastrar_novo_restaurante():
    '''Funcao para cadastro de novos restaurantes'''
    exibir_subtirulo('Cadastrar novo restaurante')
    nome_restaurante = input('Digite o nome do restaurante: ')
    categoria = input(f'Digite a categoria do restaurante {nome_restaurante}: ')

    dados_restaurante = {'nome': nome_restaurante, 'tipo': categoria, 'status': False}
    restaurantes.append(dados_restaurante)
    print(f'\nRestaurante {nome_restaurante} cadastrado com sucesso!')
    voltar_menu()

def listar_restaurantes():
    '''funcao que exibi todos os restaurantes cadastrados'''
    exibir_subtirulo('Listar restaurantes cadastrados: ')
    print(f'{'Nome do restaurante'.ljust(22)} | {'Tipo do restaurante'.ljust(20)} | Status\n')
    for restaurante in restaurantes:

        nome_restaurante = restaurante['nome']
        categoria = restaurante['tipo']
        estatus = 'Ativado' if restaurante['status'] else 'Desativado'

        print(f'- {nome_restaurante.ljust(20)} | {categoria.ljust(20)} | {estatus}')

    voltar_menu()


def estado_restaurante():
    '''Funcao para alterar o estado do restaurante para ativo ou desativado'''
    exibir_subtirulo('Alternar estado do restaurante.')
    nome_restaurante = input('Digite o nome do restaurante que deseja alternar o estado: ')
    restaurante_encontrado = False

    for restaurante in restaurantes:
        if nome_restaurante == restaurante['nome']:
            restaurante_encontrado = True
            restaurante['status'] = not restaurante['status']
            mensagem = f'O restaurante {nome_restaurante} foi ativado com sucesso' if restaurante['status'] else f'O restaurante {nome_restaurante} foi desativado com sucesso.'
            print(mensagem)

    if not restaurante_encontrado:
        print('O restaurante nao foi encontrado.')

    voltar_menu()


def escolher_opcao(): 
    ''' Menu principal e a logica dele'''
    try:  
        opcao_escolhida = int(input('Escolha uma opção: '))

        if opcao_escolhida == 1: 
            cadastrar_novo_restaurante()
        elif opcao_escolhida == 2: 
            listar_restaurantes()
        elif opcao_escolhida == 3: 
            estado_restaurante()
        elif opcao_escolhida == 4: 
            finalizar_app()
        else: 
            opcao_invalida()
    except:
        opcao_invalida()

def main():
    '''Sequencia do processo do programa'''
    os.system('clear')
    exibir_nome_do_programa()
    exibir_opcoes()
    escolher_opcao()



if __name__ == '__main__':
    main()