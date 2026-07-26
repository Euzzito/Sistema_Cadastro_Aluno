from colorama import init, Fore
init(autoreset=True)

alunos = []

def error(erro):
    print(Fore.MAGENTA + f"!!! ERRO - {erro} - ERRO !!!")

def salvar_alunos_txt():
    try:
        with open("alunos.txt", "w") as arquivo:
            arquivo.write(f'{"Nome":<30}{"Idade":<10}{"Nota":<10}{"Situação":<15}\n')
            arquivo.write("-" * 80 + "\n")

            for a in alunos:
                arquivo.write(f'{a["nome"]:<30}{a["idade"]:<10}{a["nota"]:<10}{a["situacao"]:<15}\n')

        print(Fore.GREEN + "Dados salvos com sucesso!")
    except Exception as e:
        error(f"Erro ao salvar arquivo: {e}")

def pergunta(texto):
    return input(Fore.BLUE + texto).strip()

def registraraluno():

    print(Fore.LIGHTCYAN_EX + "\n=== REGISTRAR ALUNO ===\n")

    while True:
        nome = pergunta("Digite o nome do aluno: ").title()
        if not nome:
            error("O nome não pode ficar vazio")
        elif nome.replace(" ", "").isalpha():
            break
        else:
            error("Digite apenas letras")

    while True:
        entrada = pergunta("Digite a idade do aluno: ")
        try:
            idade = int(entrada)
            if idade > 0:
                break
            else:
                error("A idade deve ser maior que 0")
        except ValueError:
            error("A idade deve ser um número válido")

    while True:
        entrada = pergunta("Digite a nota do aluno: ")
        try:
            nota = float(entrada.replace(",","."))
            if 0 <= nota <= 10:
                break
            else:
                error("A nota deve estar entre 0 e 10")
        except ValueError:
            error("A nota deve ser um número válido")

    situacao = "Aprovado" if nota >= 6 else "Desaprovado"

    aluno = {
        "nome": nome,
        "idade": idade,
        "nota": nota,
        "situacao": situacao
    }

    alunos.append(aluno)

    print(Fore.GREEN + "Aluno registrado com sucesso")
    salvar_alunos_txt()

def listar_alunos():
    print(Fore.LIGHTCYAN_EX + "\n=== LISTAR ALUNOS ===\n")

    if not alunos:
        print("Nenhum aluno cadastrado.")
        return

    print(Fore.LIGHTBLUE_EX + f'{"Nome":<30}{"Idade":<10}{"Nota":<10}{"Situação":<15}')
    print("-" * 80)

    for a in alunos:
        print(Fore.LIGHTBLUE_EX + f'{a["nome"]:<30}{a["idade"]:<10}{a["nota"]:<10}{a["situacao"]:<15}')

def _editar_dados(aluno):

    while True:
        entrada = pergunta("Nova idade: ")
        try:
            idade = int(entrada)
            if idade > 0:
                break
            else:
                error("A idade deve ser maior que 0")
        except ValueError:
            error("A idade deve ser um número válido")

    while True:
        entrada = pergunta("Nova nota: ")
        try:
            nota = float(entrada.replace(",","."))
            if 0 <= nota <= 10:
                break
            else:
                error("A nota deve estar entre 0 e 10")
        except ValueError:
            error("A nota deve ser um número válido")

    aluno["idade"] = idade
    aluno["nota"] = nota
    aluno["situacao"] = "Aprovado" if nota >= 6 else "Desaprovado"

    print(Fore.GREEN + "Aluno atualizado com sucesso!")
    salvar_alunos_txt()

def editar_aluno():
    print(Fore.LIGHTCYAN_EX + "\n=== EDITAR ALUNO ===\n")

    if not alunos:
        print("Nenhum aluno cadastrado.")
        return

    nome_busca = pergunta("Digite o nome do aluno: ").title()

    for aluno in alunos:
        if aluno["nome"] == nome_busca:
            print(Fore.GREEN + f"Aluno encontrado: {aluno['nome']}")
            _editar_dados(aluno)
            return

    error("Aluno não encontrado")

def deletar_aluno():
    print(Fore.LIGHTCYAN_EX + "\n=== DELETAR ALUNO ===\n")

    if not alunos:
        print("Nenhum aluno cadastrado.")
        return

    nome_busca = pergunta("Digite o nome do aluno: ").title()

    for aluno in alunos:
        if aluno["nome"] == nome_busca:

            confirm = pergunta(f"Tem certeza que deseja deletar {aluno['nome']}? (s/n): ").lower()

            if confirm == "s":
                alunos.remove(aluno)
                print(Fore.GREEN + "Aluno deletado com sucesso!")
                salvar_alunos_txt()
            else:
                print("Cancelado")

            return

    error("Aluno não encontrado")

def menu():

    while True:

        print(Fore.LIGHTCYAN_EX + "\n=== MENU ===")
        print("=== SISTEMA DE ALUNOS ===")
        print("[1] Registrar aluno")
        print("[2] Listar alunos")
        print("[3] Editar aluno")
        print("[4] Deletar aluno")
        print("[0] Sair")

        opcao = pergunta("Escolha: ")

        if opcao == "1":
            registraraluno()

        elif opcao == "2":
            listar_alunos()

        elif opcao == "3":
            editar_aluno()

        elif opcao == "4":
            deletar_aluno()

        elif opcao == "0":
            print("Saindo...")
            break

        else:
            print("Opção inválida")

menu()