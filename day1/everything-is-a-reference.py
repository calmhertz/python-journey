x: int = 50
print(f'id(x) = {id(x):x}')

y = x
print(f'id(y) = {id(x):x}')

y = 100
print(f'x = {x} -> {id(x):x}')
print(f'y = {y} -> {id(y):x}')
