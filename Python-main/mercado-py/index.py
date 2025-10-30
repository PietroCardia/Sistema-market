import matplotlib.pyplot as plt

def mostrar_grafico(produtos):
    if not produtos:
        print("Nenhum produto para exibir no gráfico.")
        return
    nomes = [p['nome'] for p in produtos]
    quantidades = [p['quantidade'] for p in produtos]
    plt.figure(figsize=(8, 4))
    plt.bar(nomes, quantidades, color='skyblue')
    plt.xlabel('Produtos')
    plt.ylabel('Quantidade')
    plt.title('Quantidade de Produtos em Estoque')
    plt.tight_layout()
    plt.show()
    

produtos = []
proximo_id = 1

while True:
    print("\nMENU".center(15))
    print("1 - Cadastrar produto")
    print("2 - Listar todos os produtos")
    print("3 - Lançar/baixar produto (alterar quantidade)")
    print("4 - Excluir produto")
    print("5 - Sair")
    try:
        opcao = int(input("Escolha uma opção (1-5): "))
    except ValueError:
        print("Opção inválida. Digite um número de 1 a 5.")
        continue

    if opcao == 1:
        print("\nCadastrar produto")
        while True:
            nome = input("Digite o nome do produto:").strip().upper()
            if nome:
                nome = nome.title()
                break
            else:
                print("O nome não pode ser vazio. Tente novamente.")

        categoria = input("Digite a categoria do produto: ").strip().title()
        if not categoria:
            print("Categoria não pode ser vazia. Produto não será cadastrado.")
            continue

        entrada_qtd = input("Digite a quantidade do produto: ")
        if entrada_qtd.isdigit():
            quantidade = int(entrada_qtd)
        else:
            print("Quantidade inválida. Produto não será cadastrado.")
            continue

        entrada_valor = input("Digite o valor unitário do produto: ").replace(',', '.')
        try:
            valor_unitario = float(entrada_valor)
        except ValueError:
            print("Valor unitário inválido. Produto não será cadastrado.")
            continue

        valor_total = quantidade * valor_unitario

        produto = {
            'id': proximo_id,
            'nome': nome,
            'categoria': categoria,
            'quantidade': quantidade,
            'valor_unitario': valor_unitario,
            'valor_total': valor_total
        }
        produtos.append(produto)
        proximo_id += 1
        print("Produto cadastrado com sucesso!")

    elif opcao == 2:
        print("\nListar todos os produtos")
        if not produtos:
            print("Nenhum produto cadastrado!")
        else:
            for produto in produtos:
                print(f"\nID: {produto['id']}")
                print(f"  Nome: {produto['nome']}")
                print(f"  Categoria: {produto['categoria']}")
                print(f"  Quantidade: {produto['quantidade']}")
                print(f"  Valor Unitário: R$ {produto['valor_unitario']:.2f}")
                print(f"  Valor Total: R$ {produto['valor_total']:.2f}")
            mostrar_grafico(produtos)  

    elif opcao == 3:
        print("\nLançar/baixar produto")
        try:
            id_procurar = int(input("Digite o ID do produto: "))
        except ValueError:
            print("ID inválido.")
            continue
        for produto in produtos:
            if produto['id'] == id_procurar:
                print(f"Produto encontrado: {produto['nome']}")
                print(f"Quantidade atual: {produto['quantidade']}")
                print("1 - Lançar (aumentar quantidade)")
                print("2 - Baixar (diminuir quantidade)")
                acao = input("Escolha a ação (1 ou 2): ")
                if acao == "1":
                    try:
                        qtd = int(input("Digite a quantidade a lançar: "))
                        produto['quantidade'] += qtd
                    except ValueError:
                        print("Quantidade inválida.")
                        continue
                elif acao == "2":
                    try:
                        qtd = int(input("Digite a quantidade a baixar: "))
                    except ValueError:
                        print("Quantidade inválida.")
                        continue
                    if qtd > produto['quantidade']:
                        print("Quantidade insuficiente para baixar.")
                        continue
                    produto['quantidade'] -= qtd
                produto['valor_total'] = produto['quantidade'] * produto['valor_unitario']
                print("Quantidade atualizada com sucesso!")
                break
        else:
            print("Produto não encontrado.")

    elif opcao == 4:
        print("\nExcluir produto")
        if not produtos:
            print("Nenhum produto cadastrado!")
            continue
        print("Produtos cadastrados:")
        for produto in produtos:
            print(f"ID: {produto['id']} - {produto['nome']} ({produto['categoria']})")
        try:
            id_excluir = int(input("Digite o ID do produto que deseja excluir: "))
        except ValueError:
            print("ID inválido.")
            continue
        for i, produto in enumerate(produtos):
            if produto['id'] == id_excluir:
                nome_removido = produto['nome']
                produtos.pop(i)
                print(f"Produto {nome_removido} foi removido com sucesso!")
                break
        else:
            print("ID não encontrado.")

    elif opcao == 5:
        print("\nSair")
        break

    else:
        print("\nEscolha uma opção de 1 a 5.")