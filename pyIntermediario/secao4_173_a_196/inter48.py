import json
caminho_arquivo_json = 'C:\\Users\\mathe\\OneDrive\\Documentos\\CursoPython\\pyIntermediario\\arquvos_txt\\'
nome_do_arquivo_json = 'inter48.txt'
caminho_arquivo_json += nome_do_arquivo_json
# pessoa = {
#     'nome': 'Matheus Henrique',
#     'sobrenome': 'Heppe',
#     'enderecos': [
#         {'rua': 'R1', 'numero': 32},
#         {'rua': 'R2', 'numero': 55},
#     ],
#     'altura': 1.8,
#     'numeros_preferidos': (2, 4, 6, 8, 10),
#     'dev': True,
#     'nada': None,
# }


# with open(caminho_arquivo_json, 'w', encoding='utf-8') as arquivo:
#     json.dump(pessoa, 
#               arquivo,
#               ensure_ascii=False, 
#               indent=2  # Identar o arquivo .txt
#     )

with open(caminho_arquivo_json, 'r', encoding='utf-8') as arquivo:
    pessoa = json.load(arquivo)
    print(pessoa['nome'])