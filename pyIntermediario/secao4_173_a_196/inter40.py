from itertools import combinations , permutations, product
def print_iter(iterator):
    print(*list(iterator), sep='\n')
    print('-'*25)

pessoas =[
    'joão', 'Joana', 'Luiz', 'Letícia',
]
camisetas = [
    ['preta', 'beanca'],
    ['P','M','G'],
    ['Masculino','Feminino', 'Unisex'],
    ['Algodão', 'Polièster']
]


# print_iter(combinations(pessoas, 2))
# print_iter(permutations(pessoas, 2))
print_iter(product(*camisetas,))
