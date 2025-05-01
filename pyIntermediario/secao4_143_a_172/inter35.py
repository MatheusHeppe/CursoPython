
# print(globals())
# def fora(x):
#     a = x
#     def dentro():
#         print(locals())
#         return a
#     return dentro

# var_tem_dentro1 = fora(4)
# var_tem_dentro2 = fora(7)

# print(var_tem_dentro1())
# print(var_tem_dentro2())

def concatenar(string_inicial):
    valor_final = string_inicial
    
    def interna(valor_a_concatenar = ''):
        nonlocal valor_final
        valor_final += valor_a_concatenar
        return valor_final
    return interna

c = concatenar('a')
print(c('b'))
print(c('c'))
print(c('v'))
final = c()
print(final)
