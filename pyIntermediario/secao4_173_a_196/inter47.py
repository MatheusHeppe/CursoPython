import os

# Criando arquivos com Python + Context Manager with
# Usamos a função open para abrir
# um arquivo em Python (ele pode ou não existir)
# Modos:
# r (leitura), w (escrita), x (para criação)
# a (escreve ao final), b (binário)
# t (modo texto), + (leitura e escrita)
# Context manager - with (abre e fecha)
# Métodos úteis
# write, read (escrever e ler)
# writelines (escrever várias linhas)
# seek (move o cursor)
# readline (ler linha)
# readlines (ler linhas)
# Vamos falar mais sobre o módulo os, mas:
# os.remove ou unlink - apaga o arquivo
# os.rename - troca o nome ou move o arquivo
# Vamos falar mais sobre o módulo json, mas:
# json.dump = Gera um arquivo json
# json.load

caminho_arquivo = 'C:\\Users\\mathe\\OneDrive\\Documentos\\CursoPython\\pyIntermediario\\arquvos_txt\\'
caminho_arquivo += 'inter47.txt'

# arquivo = open(caminho_arquivo, 'w')
# # 
# arquivo.close()

# with open(caminho_arquivo, 'w+') as arquivo:
#     arquivo.write('Linha 1\n')
#     arquivo.write('Linha 2\n')
#     arquivo.writelines(
#         ('Linha 3\n','Linha 4\n')
#     )
#     print('-'*10)  
#     arquivo.seek(0,0)
#     print(arquivo.read())
#     print('-'*10)
#     print('Lendo')
#     arquivo.seek(0,0)
#     print(arquivo.readline(),end='') # Ler linha por linha
#     print(arquivo.readline())
#     print(arquivo.readline())
#     print('-'*10)
#     print('For readline')
#     arquivo.seek(0,0)
#     for linha in arquivo.readlines():
#         print(linha.strip())
#     ...
# print('-'*10)
# with open(caminho_arquivo, 'r') as arquivo:
#     arquivo.seek(0,0)
#     print(arquivo.read())
#     ...

    
with open(caminho_arquivo, 'w', encoding='utf-8' ) as arquivo:
    arquivo.write('atenção\n')
    arquivo.write('Linha 2\n')
    arquivo.writelines(
        ('Linha 3\n','Linha 4\n')
    )

# os.remove(caminho_arquivo)
# os.unlink(caminho_arquivo) Duas maneiras de removar arquivos .txt


# os.rename(caminho_arquivo, 'Novo nome')  Renomeia o arquivo