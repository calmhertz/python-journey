x: str = "Hello"
print("Before concat:")
print(f"x => {x} id(x) => {id(x):x}")
x += " World!"
print("After concat:")
print(f"x => {x} id(x) => {id(x):x}")
