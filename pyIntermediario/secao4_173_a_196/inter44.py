
from functools import reduce
produtos = [
    {'nome': 'Produto 5', 'preco': 10.00},
    {'nome': 'Produto 1', 'preco': 22.32},
    {'nome': 'Produto 3', 'preco': 10.11},
    {'nome': 'Produto 2', 'preco': 105.87},
    {'nome': 'Produto 4', 'preco': 69.90},
]
# def funcao_do_reduce(acumulador,produto):
#     print('Acumulador: ', acumulador)
#     print('Produto:', produto['preco'])
#     acumulador += produto['preco']
#     return round(acumulador,2)


# total = reduce(
#     funcao_do_reduce,
#     produtos,
#     0
# )

# print(total)


total = reduce(
     lambda ac,p: ac + p['preco'],
     produtos,
     0
)

print(total)

# total = 0

# for produto in produtos:
#     total += produto['preco']

# print(total)

# print(sum([p['preco'] for p in produtos]))