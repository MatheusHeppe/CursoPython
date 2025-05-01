letras = set()
while True:
    letra = input('Digite: ')
    letras.add(letra.upper())
    
    if 'L' in letras:
        print('Parabéns')
        break
    print(letras)
