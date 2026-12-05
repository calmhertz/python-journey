from re import M


class MyOwnException(Exception):
    def __init__(self, *args: object) -> None:
        super().__init__(*args)


def myFunc(a, b):
    if b == 0:
        raise MyOwnException
    else:
        print(a/b)


myFunc(5,0)
