class laptop:
    price=0
    proc=""
    ram=""
    def __init__(self):
        self.ram=""
        self.processor=""
    def display(self):
        print("ram",self.ram)
        print("Processor",self.processor)


hp=laptop()
dell=laptop()


hp.price=50000
hp.proc="i5"
hp.ram="8GB"


dell.price=60000
dell.proc="i7"
dell.ram="16GB"


hp.display()
dell.display()
