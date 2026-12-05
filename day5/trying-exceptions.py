try:
    print("trying 7/0")
    print(7/0)
except ArithmeticError as e:
    print(f"Invalid Arithmetic operation: {e.__str__()}")
else:
    print("It Worked")
finally:
    print("Exiting")

print()

try:
    print("trying 7/2")
    print(7/2)
except ArithmeticError:
    print(f"Invalid Arithmetic operation")
else:
    print("It Worked")
finally:
    print("Exiting")
