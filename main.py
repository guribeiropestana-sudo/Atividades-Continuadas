import ac3_estatisticas


def menu_principal():
    while True:
        print("\n========== PROJETO VENDAS ==========")
        print("1 - AC3: relatorios de estatisticas")
        print("0 - Sair")

        opcao = input("Escolha uma opcao: ").strip()

        if opcao == "1":
            ac3_estatisticas.menu_relatorios()
        elif opcao == "0":
            print("Encerrando o sistema.")
            break
        else:
            print("Opcao invalida. Tente novamente.")


if __name__ == "__main__":
    menu_principal()
