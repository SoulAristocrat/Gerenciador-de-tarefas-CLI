# Gerenciador de Tarefas CLI (Python)

Aplicação de linha de comando (CLI) desenvolvida em Python puro para gerenciamento de tarefas diárias (CRUD), com persistência local automática em formato JSON.

## Funcionalidades
- **Listar tarefas:** Exibe todas as tarefas cadastradas com status visual (Pendente / Concluída).
- **Adicionar tarefa:** Cadastro rápido com validação contra entradas vazias.
- **Concluir tarefa:** Marca tarefas específicas como finalizadas pelo índice.
- **Remover tarefa:** Exclusão de itens da lista com atualização imediata do arquivo.
- **Persistência em JSON:** Carregamento e salvamento automático em `tarefas.json` utilizando apenas módulos nativos (`json` e `os`).

## Tecnologias e Conceitos Aplicados
- **Python 3** (sem dependências externas)
- Manipulação de arquivos com *Context Managers* (`with open`)
- Serialização e desserialização de dados com `json`
- Tratamento de exceções (`try / except ValueError`)
- Estruturação modular com funções e entrypoint `__main__`

Como rodar:
So clonar o rep no vscode e ser feliz
