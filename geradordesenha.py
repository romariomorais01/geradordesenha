import string
import secrets
import textwrap

senha = []

def menu():
    menu = """\
============== Menu =====================
Selecione as opções para sua senha
[1] Caracteres maiúsculos
[2] Caracteres minusculos 
[3] Simbolos especiais
[4] Encerrar
===> """
    return input (textwrap.dedent(menu))

def Nova_Senha(tamanho=8 , maiuscula=True , minuscula=True , especiais=True):
    dica= input ("Para qual rede social/site estará usando essa senha?")

    caracteres = ""
    if maiuscula:
        caracteres += string.ascii_uppercase
    if minuscula:
        caracteres += string.ascii_lowercase
    if especiais:
        caracteres += string.punctuation
    caracteres += string.digits #sempre incluir números

    senha= ''.join(secrets.choice(caracteres)for _ in range (tamanho))
    print(f"sua senha para é ({dica}): {senha}")

while True:
    opcao = menu()
    if opcao == "1":
        Nova_Senha(maiuscula=True, minuscula=False, especiais=False)
    elif opcao == "2":
        Nova_Senha(maiuscula=False, minuscula=True, especiais=False)
    elif opcao == "3":
        Nova_Senha(maiuscula=False, minuscula=False, especiais=True)
    elif opcao == "4":
        print("Encerrando...")
        break
    else:
        print("Opção inválida, tente novamente.")
