import importlib

import inter34_m

print(inter34_m.var)

for i in range(10):
    # import inter34_m
    importlib.reload(inter34_m)
    print(i)

print('Fim')