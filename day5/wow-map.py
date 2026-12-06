myList = range(10)

myList = list(map(lambda x: x**2, myList))

print(myList)

myList1 = range(10)

myList = list(map(lambda x, y: x *y, myList, myList1))

print(myList)
