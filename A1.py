class IOString:
    def __init__(self):
        self.str1=" "
    def get(self):
        self.str1 = input("Please enter a word: ")
    def printNumber(self):
        print(self.str1.upper())

str1 = IOString()
str1.get()
str1.printNumber()