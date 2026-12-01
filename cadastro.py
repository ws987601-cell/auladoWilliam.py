# SISTEMA DE GERENCIAMENTO DE USUÁRIOS

usuarios = [
    {
        "nome": "Administrador",
        "login": "admin",
        "senha": "123"
    }
]

logado = False
usuario_logado = ""

while True:
    print("\033c", end="")

    print("#########################################")
    print("SISTEMA DE CADASTRO DE USUÁRIOS")
    print("#########################################\n")

    # LOGIN
    if not logado:
        print("=== LOGIN ===")

        login = input("Digite seu login: ")
        senha = input("Digite sua senha: ")

        usuario_encontrado = None

        for usuario in usuarios:
            if usuario["login"] == login:
                usuario_encontrado = usuario
                break

        if usuario_encontrado is not None and usuario_encontrado["senha"] == senha:
            print(f"\nLogin realizado! Bem-vindo, {login}!")
            usuario_logado = login
            logado = True
            input("ENTER para continuar...")

        else:
            input("\nLogin ou senha inválidos! ENTER para tentar novamente.")

    # MENU PRINCIPAL
    else:
        print("=== MENU PRINCIPAL ===")
        print(f"Usuário logado: {usuario_logado}\n")

        print("1 - Inserir usuário")
        print("2 - Pesquisar usuário")
        print("3 - Remover usuário")
        print("4 - Listar todos os usuários")
        print("5 - Logout")
        print("6 - Encerrar")

        opcao = input("\nEscolha uma opção: ")

        # CADASTRAR USUÁRIO
        if opcao == "1":
            print("\n=== CADASTRAR USUÁRIO ===")

            nome = input("Digite o nome: ").strip()
            login = input("Digite o login: ").strip()
            senha = input("Digite a senha: ")

            if nome == "" or login == "":
                input("\nNome e login não podem ficar vazios. ENTER para continuar.")

            elif any(u["login"] == login for u in usuarios):
                input("\nEsse login já está cadastrado! ENTER para continuar.")

            elif len(senha) < 4:
                input("\nA senha deve ter pelo menos 4 caracteres. ENTER para continuar.")

            else:
                novo_usuario = {
                    "nome": nome,
                    "login": login,
                    "senha": senha
                }

                usuarios.append(novo_usuario)

                input("\nUsuário cadastrado com sucesso! ENTER para continuar.")

        # PESQUISAR USUÁRIO
        elif opcao == "2":
            print("\n=== PESQUISAR USUÁRIO ===")

            pesquisa = input("Digite o login do usuário: ").strip()

            encontrado = False

            for usuario in usuarios:
                if usuario["login"] == pesquisa:
                    print("\nUsuário encontrado!")
                    print(f"Nome: {usuario['nome']}")
                    print(f"Login: {usuario['login']}")
                    encontrado = True
                    break

            if not encontrado:
                print("\nUsuário não encontrado.")

            input("\nENTER para continuar...")

        # REMOVER USUÁRIO
        elif opcao == "3":
            print("\n=== REMOVER USUÁRIO ===")

            remover = input("Digite o login do usuário: ").strip()

            if remover == "admin":
                input("\nNão é permitido remover o administrador. ENTER para continuar.")

            else:
                encontrado = False

                for usuario in usuarios:
                    if usuario["login"] == remover:
                        usuarios.remove(usuario)
                        encontrado = True
                        break

                if encontrado:
                    print("\nUsuário removido com sucesso!")
                else:
                    print("\nUsuário não encontrado.")

                input("ENTER para continuar...")

        # LISTAR USUÁRIOS
        elif opcao == "4":
            print("\n=== LISTA DE USUÁRIOS ===")

            if len(usuarios) == 0:
                print("Nenhum usuário cadastrado.")

            else:
                for usuario in usuarios:
                    print(f"Login: {usuario['login']} | Nome: {usuario['nome']}")

            input("\nENTER para continuar...")

        # LOGOUT
        elif opcao == "5":
            print("\nFazendo logout...")

            usuario_logado = ""
            logado = False

            input("ENTER para voltar ao login...")

        # ENCERRAR
        elif opcao == "6":
            print("\nEncerrando o sistema... Até logo!")
            break

        else:
            input("\nOpção inválida! ENTER para continuar...")