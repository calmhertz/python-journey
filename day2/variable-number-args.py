def mySum(*args):
    print(args)
    return sum(args)

def myPrint(**kwargs):
    for key, value in kwargs.items():
        print(f"Key = {key} Value = {value}")


print(mySum(3,2,6,8,3,2,6,9))

myPrint(car="suzuki", bike="honda", phone="samsung")
