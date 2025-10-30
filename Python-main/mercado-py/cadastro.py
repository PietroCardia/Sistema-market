import csv
import pandas as pd
from tabulate import tabulate

estoque = []

def mostrar_pilha():
    df = pd.DataFrame(estoque)
    print("\n=== ESTOQUE DE PRODUTOS ===")
    print(tabulate(df, headers="keys", tablefmt="grid", showindex=False))


def exportar_dados():
    while True:
        opcao = input("Deseja exportar os dados? (1 - Excel, 2 - CSV, 3 - Não exportar): ").strip()
        if opcao == "1":
            try:
                df = pd.DataFrame(estoque)
                df.to_excel("estoque.xlsx", index=False)
                print("Dados exportados com sucesso para 'estoque.xlsx'.")
            except Exception as e:
                print(f"Erro ao exportar para Excel: {e}")
            break
        elif opcao == "2":
            try:
                with open("estoque.csv", mode="w", newline="", encoding="utf-8") as file:
                    writer = csv.DictWriter(file, fieldnames=["Código", "Descrição do Item", "Categoria", "Unidade"])
                    writer.writeheader()
                    writer.writerows(estoque)
                print("Dados exportados com sucesso para 'estoque.csv'.")
            except Exception as e:
                print(f"Erro ao exportar para CSV: {e}")
            break
        elif opcao == "3":
            print("Exportação cancelada.")
            break
        else:
            print("Opção inválida. Tente novamente.")

def cadastrar_produto():
    while True:
        deseja_cadastrar = input("Deseja cadastrar um novo produto? (s/n): ").strip().lower()
        if deseja_cadastrar == 'n':
            print("Cadastro de produtos encerrado.")
            break
        elif deseja_cadastrar != 's':
            print("Resposta inválida. Por favor, digite 's' para sim ou 'n' para não.")
            continue

        try:
            codigo = int(input("Digite o código do produto: "))
            if any(produto["Código"] == codigo for produto in estoque):
                print("Código já cadastrado. Tente novamente com um código diferente.")
                continue

            descricao = input("Digite a descrição do produto: ").strip()
            if not descricao:
                print("Descrição não pode ser vazia. Tente novamente.")
                continue

            categoria_map = {'1': 'Matéria-Prima', '2': 'Produto Acabado'}
            while True:
                escolha = input("Digite a categoria do produto (1-Matéria-Prima ou 2-Produto Acabado): ").strip()
                if escolha in categoria_map:
                    categoria = categoria_map[escolha]
                    break
                print("Categoria inválida. Digite 1 para Matéria-Prima ou 2 para Produto Acabado.")

            unidade = input("Digite a unidade do produto (kg, L, un, etc.): ").strip()
            if not unidade:
                print("Unidade não pode ser vazia. Tente novamente.")
                continue

            quantidade = float(input("Digite a quantidade do produto: ").replace(',', '.'))

        except ValueError:
            print("Entrada inválida. Certifique-se de digitar os valores corretamente.")
            continue

        produto = {
            "Código": codigo,
            "Descrição do Item": descricao,
            "Categoria": categoria,
            "Unidade": unidade,
            "Quantidade": quantidade
        }
        estoque.append(produto)
        print("Produto cadastrado com sucesso!!!\n")


    mostrar_pilha()

    exportar_dados()

print("Bem-vindo ao sistema de cadastro de produtos.")
cadastrar_produto()