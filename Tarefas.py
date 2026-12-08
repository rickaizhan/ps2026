tarefas = []

def adicionar_tarefa(nome):
    tarefas.append(nome)

def listar_tarefas():
    print("Lista de tarefas:")
    for tarefa in tarefas:
        print("-", tarefa)
