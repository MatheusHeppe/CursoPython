
nome = 'Matheus Henrique'
altura = 1.75
peso = 83
imc = ...

imc = peso /(altura * altura)
#f-strings
linha = f'{nome} tem {altura:.2f} de altura, pesa {peso} quilo e seu imc é {imc:.2f}'

print(nome , 'tem', altura, 'de altura,','pesa',peso, 'quilo e seu imc é',imc)
print(linha)