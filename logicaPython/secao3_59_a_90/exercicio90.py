import os

lista_de_compras = []
sair = True

while sair:
    print('Selecione uma opção')
    menu = input('[i]nserir [a]pagar [l]istar [s]air: ')
    if menu not in 'ials':
        os.system('cls')
        print('Valor ínvalido!')
        continue
    if menu == 'i':
        lista_de_compras.append(input('Digite seu produto:  '))
        os.system('cls')
    if menu == 'a':
        os.system('cls')
        for indice, produto in enumerate(lista_de_compras):
            print(indice , produto,)
        indi = input('Escolha um indice para excluir: ')
        os.system('cls')
        if indi.isdigit():
            int_indi = int(indi)
            if int(int_indi) in range(0,len(lista_de_compras)):
                produto_deletado = lista_de_compras.pop(int_indi)
                print(f'Excluid0 produto {produto_deletado} do índice {int_indi}! ')
            else:
                print('Indice inválido')
        else:
            print('Isso não é um número!')
    if menu == 'l':
        os.system('cls')
        if len(lista_de_compras) <= 0:
            print('Sua lista está vazia!')
        else:
            for indice, produto in enumerate(lista_de_compras):
                print(f'{indice}-{produto}')
    if menu == 's':
        sair = False
            

