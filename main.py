import json
import os 

ARQUIVO = "pecas.json" 


def carregar_pecas():
    if os.path.exists(ARQUIVO):
        with open(ARQUIVO, "r", encoding="utf-8") as arquivo:
            return json.load(arquivo)
    else:
        return[]
    

def salvar_pecas(pecas):
    with open(ARQUIVO, "w", encoding="utf-8") as arquivo:
        json.dump(pecas, arquivo, indent=4, ensure_ascii=False)


def formatar_preco(valor):
    return f"R$ {valor:.2f}".replace(".",",")


def mostrar_status(estoque):
    if estoque > 0:
        return "Disponível"
    else:
        return "Indisponível"
    

def listar_peca():
    print("\n=== LISTA DE PEÇAS ===")

    for peca in pecas:
        print(
            f"{peca['nome']} | "
            f"Categoria: {peca['categoria']} | "
            f"Preço: {formatar_preco(peca['preco'])} | "
            f"Estoque: {peca['estoque']} | "
            f"Status: {mostrar_status(peca['estoque'])}"
        )


def buscar_peca():
    busca = input("Digite o nome da peça: ").lower()
    encontrou = False

    for peca in pecas:
        if busca in peca["nome"].lower():
            print(
                f"\nPeça encontrada: {peca['nome']} | "
                f"Preço: {formatar_preco(peca['preco'])} | "
                f"Estoque: {peca['estoque']} | "
                f"Status: {mostrar_status(peca['estoque'])}"
            )
            encontrou = True

    if not encontrou:
        print("Peça não encontrada.")


def filtrar_categoria():
    categoria = input("Digite a categoria: ").lower()
    encontrou = False

    for peca in pecas:
        if categoria in peca["categoria"].lower():
            print(f"{peca['nome']} - {formatar_preco(peca['preco'])}")
            encontrou = True

        if not encontrou:
            print("Nenhuma peça encontrada nessa categoria.")


def cadastrar_peca():
    nome = input("Nome da peça: ")
    categoria = input("Categoria: ")

    try:
        preco = float(input("Preço: ").replace(",", "."))
        estoque = int(input("Estoque: "))

        nova_peca = {
            "nome": nome,
            "categoria": categoria,
            "preco": preco,
            "estoque": estoque
        }

        pecas.append(nova_peca)
        salvar_pecas(pecas)

        print("Peça cadastrada com sucesso!")

    except ValueError:
        print("Erro: preço ou estoque inválido.")


def atualizar_estoque(pecas):
    buscar = input("Digite o nome da peça para atualizar o estoque: ").lower()
    encontrou = False

    for peca in pecas:
        if buscar in peca["nome"].lower():
            print(f"Peça encontrada: {peca['nome']}")
            print(f"Estoque atual: {peca['estoque']}")

            try:
                novo_estoque = int(input("Novo estoque: "))
                peca["estoque"] = novo_estoque
                salvar_pecas(pecas)
                encontrou = True

            except ValueError:
                print("Erro: estoque inválido.")
                

        if not encontrou:
            print("Peça não encontrada.")


pecas = carregar_pecas()


while True:
    print("\n=== SISTEMA DE PEÇAS AUTOMOTIVAS ===")
    print("1 - Listar peças")
    print("2 - Buscar peças")
    print("3 - Filtrar por categoria")
    print("4 - Cadastrar nova peça")
    print("5 - Atualizar estoque")
    print("6 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        listar_peca()

    elif opcao == "2":
        buscar_peca()

    elif opcao == "3":
        filtrar_categoria()

    elif opcao == "4":
        cadastrar_peca()

    elif opcao == "5":
        atualizar_estoque(pecas)

    elif opcao == "6":
        print("Sistema Encerrado.")
        break

    else:
        print("Opção inválida.")

