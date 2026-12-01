# gerenciador de  tarefas ou estudos no terminal, com persistencia em JSONn

import json
import os

ARQUIVO_DADOS="tarefas.json"

def carregar_tarefas():
    # aqui e pra checar se o arquivo ja existe, se nao existir vai começar com a lista vazia
    if not os.path.exists(ARQUIVO_DADOS):
        return []

    with open(ARQUIVO_DADOS, "r", encoding="utf-8") as arquivo:
        return json.load(arquivo)
    ## o .load vai ler o arquivo e transformar em uma lista de dicionarios

# nesses open r = read, w = write, a = append, r+ = read and write, w+ = write and read (overwrites), a+ = append and read

def salvar_tarefas(tarefas):
    # abre ou cria o arquivo em modo escrita e salva a lista ja formatada
    with open(ARQUIVO_DADOS, "w", encoding="utf-8") as arquivo:
        json.dump(tarefas, arquivo, indent=4, ensure_ascii=False)
        # o .dump vai transformar a lista de dicionarios em JSON e salvar no arquivo
## indent formata o JSOn quebrando linha pra ficar legivel aqui no vs code


# as funções abaixo vao ser as funções CRUD que vao adicionar, concluir, listar e remover tarefas :D

        ## def é a declaração de metodo em python, em java seria algo tipo " public static void listarTarefas(List<Tarefa> tarefas) " ( isso se nao retornasse nada)
def listar_tarefas(tarefas):
    print("\n--- SUAS TAREFAS ---")
    if not tarefas:
        print("Nenhuma tarefa cadastrada ainda.\n")
        return

    # enumerate e tipo o int i = 0; i< função, so que entrega o mesmo tempo o numero de posição, ai fica mais "amigavel" para o usuario, pq ele vai ver 1,2,3 e nao 0,1,2
    for indice, tarefa in enumerate(tarefas, start=1):
        status = "Concluido" if tarefa["concluida"] else "Pendente"
        print(f"{indice}. [{status}] {tarefa['titulo']}")
    print()


def adicionar_tarefa(tarefas):
    titulo = input("Digite o título da nova tarefa: ").strip()
    ## .strip tira os espaços em branco 
    if not titulo:
        print("O título não pode ficar vazio!\n")
        return

    tarefas.append({"titulo": titulo, "concluida": False})
    salvar_tarefas(tarefas)
    print(f"Tarefa '{titulo}' adicionada com sucesso!\n")


def concluir_tarefa(tarefas):
    listar_tarefas(tarefas)
    if not tarefas:
        return

    try:
        numero = int(input("Digite o número da tarefa para concluir: "))
        if 1 <= numero <= len(tarefas):
            tarefas[numero - 1]["concluida"] = True
            salvar_tarefas(tarefas)
            print("Tarefa marcada como concluída!\n")
        else:
            print("Número de tarefa inválido!\n")
    except ValueError:
        print("Por favor, digite apenas números.\n")


def remover_tarefa(tarefas):
    listar_tarefas(tarefas)
    if not tarefas:
        return

    try:
        numero = int(input("Digite o número da tarefa para remover: "))
        if 1 <= numero <= len(tarefas):
            removida = tarefas.pop(numero - 1)
            salvar_tarefas(tarefas)
            print(f"Tarefa '{removida['titulo']}' removida!\n")
        else:
            print("Número de tarefa inválido!\n")
    except ValueError:
        print("Por favor, digite apenas números.\n")

        ## agora aqui fica o MENU INTERATIVO que vai rodar o que ta acima em loop no terminal

def main():
    tarefas = carregar_tarefas()

    # tudo autoexplicativo aqui acredito
    while True:
        print("=== GERENCIADOR DE TAREFAS ===")
        print("1. Listar tarefas")
        print("2. Adicionar tarefa")
        print("3. Concluir tarefa")
        print("4. Remover tarefa")
        print("0. Sair")

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            listar_tarefas(tarefas)
        elif opcao == "2":
            adicionar_tarefa(tarefas)
        elif opcao == "3":
            concluir_tarefa(tarefas)
        elif opcao == "4":
            remover_tarefa(tarefas)
        elif opcao == "0":
            print("Saindo!!!\n")
            break
        else:
            print("Opção inválida! Tente novamente.\n")

# isso aqui em baixo e literalmente o " public static void main" que usamos no java
#ele vai rodar o main que ta la em cima caso seja executado diretamente no terminal, se nao ele nao vai executar nada automaticamente
if __name__ == "__main__":
    main()

    # bom, identação no python e importante diferente do java, muito chato!
