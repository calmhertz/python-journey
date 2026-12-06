class Trie():
    value: str
    children: dict

    def __init__(self, v: str):
        self.value: str = v
        self.children: dict = dict()

    def addChild(self, v: str):
        self.children[v] = Trie(v)
