# Exercício - Unir listas
# Crie uma função zipper (como o zipper de roupas)
# O trabalho dessa função será unir duas
# listas na ordem.
# Use todos os valores da menor lista.
# Ex.:
# Resultado
# [('Salvador', 'BA'), ('Ubatuba', 'SP'), ('Belo Horizonte', 'MG')]


lista_cidades =['Salvador', 'Ubatuba', 'Belo Horizonte']
lista_estados =['BA', 'SP', 'MG', 'RJ']

# def zipper(lista_menor,lista_maior):
#     lista_resultado = []
#     tupla_temporaria = ()
#     for indice, __ in enumerate(lista_menor):
#         tupla_temporaria = (lista_menor[int(indice)],lista_maior[int(indice)])
#         lista_resultado.append(tupla_temporaria)
#     return lista_resultado
        
        

# def menorLista(func,lista1,lista2):
#     if len(lista1) <= len(lista2):
#         return func(lista1,lista2)
#     else:
#         return func(lista2,lista1)
    
# print(menorLista(zipper,lista_estados,lista_cidades))

from itertools import zip_longest

print(list(zip(lista_cidades,lista_estados, )))
print('-'*50)
fillvalue = 'Sem cidade' if len(lista_cidades) < len(lista_estados) else 'Sem Estados'
resultado = list(zip_longest(lista_cidades, lista_estados, fillvalue=fillvalue))
print(resultado)
