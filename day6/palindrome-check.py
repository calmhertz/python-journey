A: str = input("Enter a string: ")
a: list = list(A)

n: int = len(a) - 1
i: int = 0

isPalindrome = True
while i < (n//2):
    if a[i] != a[n-i]:
        isPalindrome = False
        break
    i += 1

print("Yes") if isPalindrome else print("No")
