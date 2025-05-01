# def duplicar (numero):
#     return numero * 2

# def triplicar (numero):
#     return numero * 3

# def quadruplicar (numero):
#     return numero * 4

# numero_str = input('Digite um número: ')

# if numero_str.isdigit() and numero_str != '0':
#     numero_int = int(numero_str)
#     resultado = quadruplicar(triplicar(duplicar(numero_int)))
#     print(resultado)
# else:
#     if not numero_str.isdigit():
#         print('Digite um número!')
#     elif numero_str == '0':
#         print('Qualquer número multiplicado por zero é igual a zero!')


def criar_multiplicador(multiplicador):
    def multiplicar(numero):
        return numero * multiplicador
    return multiplicar


duplicar = criar_multiplicador(2)
triplicar = criar_multiplicador(3)
quadruplicar = criar_multiplicador(4)

print(duplicar(2))
print(triplicar(2))
print(quadruplicar(2))