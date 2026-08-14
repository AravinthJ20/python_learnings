class a():
    def __init__(self):
        print("A")
    def display(self):
        print("you are in class A")
class b():
    def __init__(self):
        super().__init__()
        print("B")
    def display(self):
        print("your are in class B")
# class c(b,a): when you super constuctor call in multiple inheritance the first parent(left side) only will be call
class c(b,a):
    def __init__(self):
        super().__init__()
        print("c")
    def display(self):
        print("you are in class c")
obj=c()
