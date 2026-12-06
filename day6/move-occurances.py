X: str = input("Enter the String:")
k: str = input("Enter the Key:")
x: list = list(X)

def moveChar(x:list, k: str) -> list:
    left: int = -1
    for i in range(len(x)):
        if x[i] == k:
            temp: str = x[i]
            for j in range(i, left, -1):
                x[j] = x[j-1]
            left += 1
            x[left] = temp
    return x

x = moveChar(x, k)
X = "".join(x)
print(X)
