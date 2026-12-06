A: str = input("Enter the string: ")

def compressChars(A: str) -> str:
    a: list = list(A)
    n: int = len(a)
    i: int = 0
    while i < n-1:
        if a[i+1] == a[i]:
            for j in range(i+1, n-1):
                a[j] = a[j+1]
            n -= 1 
        else:
            i += 1
    A = "".join(a[0:n])
    return A

print(compressChars(A))
