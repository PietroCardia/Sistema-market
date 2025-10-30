from datetime import datetime, timedelta

funcionarios = []

def deseja_continuar():
    while True:
        try:
            opcao = int(input("Deseja continuar com o procedimento atuaL ?  (1 - Sim / 2 - Não): "))
            if opcao == 1:
                return True
            elif opcao == 2:
                return False
            else:
                print("Opção inválida. Digite 1 para Sim ou 2 para Não.")

        except ValueError:
            print("Entrada inválida. Por favor, digite um número válido.")

def cadastrar_funcionario() :
    while True:
        print("\nCadastro de Funcionário")
        while True:
             nome = input("Digite o nome do funcionário: ")
             if nome:
                nome = nome.title()
                break
             else:
                print("Nome não pode estar vazio. Tente novamente.")
                continue

        entrada_idade =input("Digite a idade do funcionário: ")
        if entrada_idade.isdigit():
            idade = int(entrada_idade)
        else:
            print("Idade inválida. Currículo não será cadastrado.")
            continue
        cargo = input("Digite o cargo do funcionário: ")

        while True:
            try:
                salario = float(input("Digite o salário do funcionário: "))
                break
            except ValueError:
                print("Salário inválido. Digite um número válido.")

        
        while True:
            data_input = input("Digite a data de admissão do funcionário (DD/MM/AAAA): ")
            try:
                data_admissao = datetime.strptime(data_input, "%d/%m/%Y")
                break
            except ValueError:
                print("Formato inválido. Use DD/MM/AAAA")


        funcionario = {
            "nome": nome,
            "idade": idade,
            "cargo" : cargo,
            "salario": salario,
            "data_admissao": data_admissao
        }

        funcionarios.append(funcionario)

        print("Funcionário cadastrado com sucesso!")

        if not deseja_continuar():
            print("\nEncerrando cadastro de funcionários...")
            break
        
                
def tempo_de_empresa(data_admissao):
    hoje = datetime.now()
    tempo = hoje - data_admissao
    return tempo.days // 365

def media_salarial():
    if not funcionarios:
        print("\nNenhum funcionário cadastrado!")
        return 0.0
    
    total_funcionarios = len(funcionarios)
    soma_salarios = sum(funcionario['salario'] for funcionario in funcionarios)
    media = soma_salarios / total_funcionarios
    print(f"\nMédia salarial dos funcionários: R$ {media:.2f}")
    print(f"Total de funcionários: {total_funcionarios}")
    return media

def listar_funcionarios():
    if not funcionarios:
        print("\nNenhum funcionário cadastrado!")
        return
    
    print("\nLista de Funcionários:")
    print("-" * 50)
    for funcionario in funcionarios:
        print(f"Nome: {funcionario['nome']}")
        print(f"Idade: {funcionario['idade']} anos")
        print(f"Cargo: {funcionario['cargo']}")
        print(f"Salário: R$ {funcionario['salario']:.2f}")
        print(f"Data de Admissão: {funcionario['data_admissao'].strftime('%d/%m/%Y')}")
        print(f"Tempo de empresa: {tempo_de_empresa(funcionario['data_admissao'])} anos")
        print("-" * 50)

def buscar_funcionario():
    while True:
        if not funcionarios:
            print("\nNenhum funcionário cadastrado!")
            break

        nome_busca = input("Digite o nome do funcionário que deseja buscar: ")

        for funcionario in funcionarios:
            if funcionario['nome'].lower() == nome_busca.lower():
                print(f"\nFuncionário encontrado: {funcionario['nome']}")
                print(f"Idade: {funcionario['idade']} anos")
                print(f"Cargo: {funcionario['cargo']}")
                print(f"Salário: R$ {funcionario['salario']:.2f}")
                print(f"Data de Admissão: {funcionario['data_admissao'].strftime('%d/%m/%Y')}")
                print(f"Tempo de empresa: {tempo_de_empresa(funcionario['data_admissao'])} anos")
                break
            else:
                print("\nNenhum funcionário cadastrado com esse nome!")
                break
        if not deseja_continuar():
            print("\nEncerrando busca de funcionários...")
            break

def menu():
    while True:
        print("\nMenu de Funcionários")
        print("1. Cadastrar Funcionário")
        print("2. Listar Funcionários")
        print("3. Buscar Funcionário")
        print("4. Média Salarial")
        print("5. Sair")

        escolha = input("Escolha uma opção (1-5): ")

        if escolha == '1':
            cadastrar_funcionario()
        elif escolha == '2':
            listar_funcionarios()
        elif escolha == '3':
            buscar_funcionario()
        elif escolha == '4':
            media_salarial()
        elif escolha == '5':
            print("Saindo do programa...")
            break
        else:
            print("Opção inválida. Tente novamente.")

if __name__ == "__main__":
    menu()
