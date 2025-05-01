# copy, sorted, produtos.sort
# Exercícios
# Aumente os preços dos produtos a seguir em 10%
# Gere novos_produtos por deep copy (cópia profunda)
produtos = [
    {'nome': 'Produto 5', 'preco': 10.00},
    {'nome': 'Produto 1', 'preco': 22.32},
    {'nome': 'Produto 3', 'preco': 10.11},
    {'nome': 'Produto 2', 'preco': 105.87},
    {'nome': 'Produto 4', 'preco': 69.90},
]
# Ordene os produtos por nome decrescente (do maior para menor)
# Gere produtos_ordenados_por_nome por deep copy (cópia profunda)
# Ordene os produtos por preco crescente (do menor para maior)
# Gere produtos_ordenados_por_preco por deep copy (cópia profunda)
import copy

def aumento_preco_pr(preco,porcentagem_aumento=10):
    novo_preco = round(preco + (preco * (porcentagem_aumento/100)),2)
    return novo_preco

def produto_nome_maior_menor(lista_produtos,ordenar,decre_crese=True):
    lista_produtos.sort(key=lambda x: x[ordenar], reverse=decre_crese)
    return lista_produtos

novos_produtos = copy.deepcopy(produtos)
for lista_produtos in novos_produtos:
    preco_atualizado=aumento_preco_pr(lista_produtos['preco'])
    lista_produtos['preco'] = preco_atualizado
    print(f'{lista_produtos['nome']}: R${preco_atualizado}')
print(*produtos, sep='\n')
print('-'*50)

copy_ordenar_nome_novos_produtos = copy.deepcopy(novos_produtos)
lista_produto_maior_menor = produto_nome_maior_menor(copy_ordenar_nome_novos_produtos,'nome')
for produtos_ordenado in lista_produto_maior_menor:
    print(f'{produtos_ordenado['nome']}: R${produtos_ordenado['preco']}')
print(*produtos, sep='\n')
print('-'*50)


copy_ordenar_preco_novos_produtos = copy.deepcopy(novos_produtos)
lista_produto_menor_maior = produto_nome_maior_menor(copy_ordenar_preco_novos_produtos,'preco',False)
for produtos_ordenado in lista_produto_menor_maior:
    print(f'{produtos_ordenado['nome']}: R${produtos_ordenado['preco']}')
print(*produtos, sep='\n')
print('-'*50)
