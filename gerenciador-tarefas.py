artefas = []

opcao = 0

while opcao != 5:

    print("\n=== GERENCIADOR DE TAREFAS ===")
    print("1 - Adicionar tarefa")
    print("2 - Ver tarefas")
    print("3 - Concluir tarefa")
    print("4 - Remover tarefa")
    print("5 - Sair")

    opcao = int(input("Escolha uma opção: "))

    if opcao == 1:
        tarefa = input("Digite a tarefa: ")
        tarefas.append(tarefa)
        print("Tarefa adicionada!")

    elif opcao == 2:
        if len(tarefas) == 0:
            print("Nenhuma tarefa cadastrada.")
        else:
            print("\nLista de tarefas:")
            for i in range(len(tarefas)):
                print(i, "-", tarefas[i])

    elif opcao == 3:
        if len(tarefas) == 0:
            print("Nenhuma tarefa cadastrada.")
        else:
            for i in range(len(tarefas)):
                print(i, "-", tarefas[i])

            posicao = int(input("Qual tarefa foi concluída? "))
            tarefas[posicao] = tarefas[posicao] + " (Concluída)"
            print("Tarefa concluída!")

    elif opcao == 4:
        if len(tarefas) == 0:
            print("Nenhuma tarefa cadastrada.")
        else:
            for i in range(len(tarefas)):
                print(i, "-", tarefas[i])

            posicao = int(input("Qual tarefa deseja remover? "))
            tarefas.pop(posicao)
            print("Tarefa removida!")

    elif opcao == 5:
        print("Programa encerrado!")

    else:
        print("Opção inválida!")
