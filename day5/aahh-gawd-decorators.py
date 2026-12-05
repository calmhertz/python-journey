def myDecorator(func):
    def myWrapper():
        print(f"Before calling the function passed to decorator")
        func()
        print(f"After")
    return myWrapper

@myDecorator
def myFunc():
    print("This function was passed to a decorator")
    print("this function was called by the myDecorator")


myFunc()
