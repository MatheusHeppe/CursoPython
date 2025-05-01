string = 'Matheus'
metodo = 'upper'
if hasattr(string, metodo):
     print(f'Exixte {metodo}')
     print(getattr(string,metodo)())
else:
     print(f'Não existe o metodo {metodo}')