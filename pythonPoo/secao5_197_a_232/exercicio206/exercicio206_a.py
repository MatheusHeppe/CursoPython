
import json
caminho_do_arquivo = r'C:\\Users\\mathe\\OneDrive\\Documentos\\CursoPython\\pythonPoo\\exercicio206\\arquivoJson.txt'
class AdicionarAtributos():
    def __init__(self,nome=None,sobrenome=None,idade=None,altura=None,ano_nascimento=None):
        self.nome = nome
        self.sobrenome = sobrenome
        self.idade = idade
        self.altura = altura
        self.ano_nascimento = ano_nascimento

    def salvarJson(self,args):
        with open(caminho_do_arquivo, 'w', encoding='utf-8') as arquivo:
            json.dump(args,arquivo,
                ensure_ascii=False, 
                indent=2  # Identar o arquivo .txt
        )
    def retornarDict(self,*args):
        return vars(self)
        
        
p1 = AdicionarAtributos('Matheus','Henrique',19,1.75,2005)
p2 = AdicionarAtributos('Maria','Eduarda',19,1.52,2005)
p3 = AdicionarAtributos('Carla','Mariana',40,1.65,1983)

lista = [p1.retornarDict(),p2.retornarDict(),p3.retornarDict()]
salvar = AdicionarAtributos()
salvar.salvarJson(lista)
# p1.salvarJson(lista)


