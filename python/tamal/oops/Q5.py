class PlayStr:
    def __init__(self):
        self.inp_str = ""
    def getString(self):
        self.inp_str = input("Enter a String: ")
    def printString(self):
        print(self.inp_str.upper())


def test():
    o1 = PlayStr()
    o1.getString()
    o1.printString()

test()