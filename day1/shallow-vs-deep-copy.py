import copy

x: list = [1,2,3,4,5,[6,7,8,9,0]]
print(x)

print("Shallow")
y: list = x[:]
print(f"x => {x}")
print(f"y => {y}")
print("Mutating y")
y[-1][-1] = 5
y[-2] = 69
print(f"x => {x}")
print(f"y => {y}")

print("Deep")
z: list = copy.deepcopy(x)
print(f"x => {x}")
print(f"z => {z}")
print("Mutating z")
z[-1][-1] = 10
z[-2] = 67
print(f"x => {x}")
print(f"z => {z}")

