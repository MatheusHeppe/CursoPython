import json

from exercicio206_a import caminho_do_arquivo

class ImportJson():
    def __init__(self,path_json):
        self.path_json = path_json

    def loadJson(self):
        with open(self.path_json, 'r', encoding='utf-8') as arquivo:
            pessoa = json.load(arquivo)
            for itens in pessoa:
                for atributo in itens:
                    print(f'{atributo}: {itens[atributo]} ')
                print()

loadPessoa = ImportJson(caminho_do_arquivo)
loadPessoa.loadJson()
