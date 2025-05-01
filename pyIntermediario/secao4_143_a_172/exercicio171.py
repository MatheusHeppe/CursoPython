# Considerando duas listas de inteiros ou floats (lista A e lista B)
# Some os valores nas listas retornando uma nova lista com os valores somados:
# Se uma lista for maior que a outra, a soma só vai considerar o tamanho da
# menor.
# Exemplo:
lista_a = [1, 24, 3, 4, 5, 6, 7]
lista_b = [1, 2, 3, 4]
resultado_lista = []
def somar_valores(lista1,lista2):
    lista_menor = min(len(lista1),len(lista2))
    for i in range(lista_menor):
        resultado_lista.append(lista1[i] + lista2[i])
    return resultado_lista

print(somar_valores(lista_a,lista_b))
        
# lista_soma = [x + y for x, y in zip(lista_a, lista_b)]
# print(lista_soma)