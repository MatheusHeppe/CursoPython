# Métodos em instâncias de classes Python
# Hard coded - É algo que foi escrito diretamente no código
# Entendendo self em classes Python
# Classe - Molde (geralmente sem dados)
# Instância da class (objeto) - Tem os dados
# Uma classe pode gerar várias instâncias.
# Na classe o self é a própria instância.

class Carro:
    def __init__(self, nome,marca):
        self.nome = nome
        self.marca = marca

    def acelerar(self):
        print(f'{self.marca} {self.nome} está acelerando...')


string = 'Luiz'
print(string.upper())

fusca = Carro('Fusca','Ford')
print(fusca.nome)
fusca.acelerar()

celta = Carro(nome='Celta',marca='Chevrolet')
print(celta.nome)
celta.acelerar()
 