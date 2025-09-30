import sys
import os
import filme as Filmes

def limpar_console():
    os.system('cls' if os.name == 'nt' else 'clear')

def mostrar_menu():
    print("\n🎬 *** Menu Filmes *** 🎬")
    print("1 - Inserir Filme")
    print("2 - Listar Filmes")
    print("3 - Atualizar Título")
    print("4 - Atualizar Gênero")
    print("5 - Atualizar Status")
    print("6 - Atualizar Nota")
    print("7 - Excluir Filme")
    print("0 - Sair")

def insert():
    titulo = input("Digite o título do filme/série: ").strip()
    genero = input("Digite o gênero: ").strip()
    status = input("Status (assistido/pendente): ").strip()
    try:
        nota = float(input("Digite a nota (0-10, ou deixe em branco se pendente): ") or 0)
    except ValueError:
        nota = None
    Filmes.inserir_filme(titulo, genero, status, nota)

def listar():
    limpar_console()
    Filmes.listar_filmes()

def atualizar_titulo():
    listar()
    try:
        id_filme = int(input("Digite o ID do filme: "))
        novo_titulo = input("Novo título: ").strip()
        Filmes.atualizar_titulo(id_filme, novo_titulo)
    except ValueError:
        print("⚠️ ID inválido.")

def atualizar_genero():
    listar()
    try:
        id_filme = int(input("Digite o ID do filme: "))
        novo_genero = input("Novo gênero: ").strip()
        Filmes.atualizar_genero(id_filme, novo_genero)
    except ValueError:
        print("⚠️ ID inválido.")

def atualizar_status():
    listar()
    try:
        id_filme = int(input("Digite o ID do filme: "))
        novo_status = input("Novo status (assistido/pendente): ").strip()
        Filmes.atualizar_status(id_filme, novo_status)
    except ValueError:
        print("⚠️ ID inválido.")

def atualizar_nota():
    listar()
    try:
        id_filme = int(input("Digite o ID do filme: "))
        nova_nota = float(input("Digite a nova nota (0-10): "))
        Filmes.atualizar_nota(id_filme, nova_nota)
    except ValueError:
        print("⚠️ Valor inválido.")

def excluir():
    listar()
    try:
        id_filme = int(input("Digite o ID do filme a excluir: "))
        Filmes.excluir_filme(id_filme)
    except ValueError:
        print("⚠️ ID inválido.")

def main():
    Filmes.iniciar_banco()
    
    # 🔹 Inserindo exemplos automáticos (só uma vez, depois pode comentar)
    Filmes.inserir_filme("As Crônicas de Narnia","Ficção","Assistido",9.5)
    Filmes.inserir_filme("Top Gun: Maverick","Ação","Pendente",0.0)
    Filmes.inserir_filme("Anora","Drama","ASSISTIDO",6.5)

    try:
        while True:
            mostrar_menu()
            opcao = input("Digite a opção: ")
            match opcao:
                case "1":
                    insert()
                case "2":
                    listar()
                case "3":
                    atualizar_titulo()
                case "4":
                    atualizar_genero()
                case "5":
                    atualizar_status()
                case "6":
                    atualizar_nota()
                case "7":
                    excluir()
                case "0":
                    print("👋 Saindo...")
                    sys.exit(0)
                case _:
                    print("⚠️ Opção inválida.")
    except KeyboardInterrupt:
        print("\nPrograma encerrado pelo usuário.")
        sys.exit(0)

if __name__ == "__main__":
    main()