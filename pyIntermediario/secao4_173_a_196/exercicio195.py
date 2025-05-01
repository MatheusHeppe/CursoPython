# Exercício - Lista de tarefas com desfazer e refazer
# Música para codar =)
# Everybody wants to rule the world - Tears for fears
# todo = [] -> lista de tarefas
# todo = ['fazer café'] -> Adicionar fazer café
# todo = ['fazer café', 'caminhar'] -> Adicionar caminhar
# desfazer = ['fazer café',] -> Refazer ['caminhar']
# desfazer = [] -> Refazer ['caminhar', 'fazer café']
# refazer = todo ['fazer café']
# refazer = todo ['fazer café', 'caminhar']
import os
import json
caminho_arquivo = 'C:\\Users\\mathe\\OneDrive\\Documentos\\CursoPython\\pyIntermediario\\arquvos_txt\\'
caminho_arquivo += 'exercicio195.txt'

def listar(tarefas):
    print()
    if not tarefas:
        print('Nenhuma tarefa para listar')
        return

    print('Tarefas:')
    for tarefa in tarefas:
        print(f'\t{tarefa}')
    print()


def desfazer(tarefas, tarefas_refazer):
    print()
    if not tarefas:
        print('Nenhuma tarefa para desfazer')
        return

    tarefa = tarefas.pop()
    print(f'{tarefa=} removida da lista de tarefas.')
    tarefas_refazer.append(tarefa)
    print()
    listar(tarefas)
    atualizarJson(tarefas)


def refazer(tarefas, tarefas_refazer):
    print()
    if not tarefas_refazer:
        print('Nenhuma tarefa para refazer')
        return

    tarefa = tarefas_refazer.pop()
    print(f'{tarefa=} adicionada na lista de tarefas.')
    tarefas.append(tarefa)
    print()
    listar(tarefas)
    atualizarJson(tarefas)



def adicionar(tarefa, tarefas):
    print()
    tarefa = tarefa.strip()
    if not tarefa:
        print('Você não digitou uma tarefa.')
        return
    print(f'{tarefa=} adicionada na lista de tarefas.')
    with open(caminho_arquivo, 'w', encoding='utf-8' ) as arquivo:
        arquivo.write(tarefa)
    tarefas.append(tarefa)
    print()
    listar(tarefas)
    atualizarJson(tarefas)


def atualizarJson(lista):
    with open(caminho_arquivo, 'w', encoding='utf-8' ) as arquivo:
        json.dump(lista, 
              arquivo,
              ensure_ascii=False, 
              indent=2  # Identar o arquivo .txt
    )
    

def funcaoJson():
    try:
        with open(caminho_arquivo, 'r', encoding='utf-8') as arquivo:
            arquivo.seek(0,0)
            tarefa = json.load(arquivo)
    except FileNotFoundError:
        print('Nenhum arquivo criado!')
    except json.decoder.JSONDecodeError:
        print('Arquivo vazio')
    return tarefa

tarefas_refazer = []
tarefas = funcaoJson()
while True:
    print('Comandos: listar, desfazer e refazer')
    tarefa = input('Digite uma tarefa ou comando: ')

    comandos = {
        'listar': lambda: listar(tarefas),
        'desfazer': lambda: desfazer(tarefas, tarefas_refazer),
        'refazer': lambda: refazer(tarefas, tarefas_refazer),
        'clear': lambda: os.system('cls'),
        'adicionar': lambda: adicionar(tarefa, tarefas),
    }
    comando = comandos.get(tarefa) if comandos.get(tarefa) is not None else \
        comandos['adicionar']
    comando()
