class laptop:
    chargertype="C-Type"
    def __init__(self):
        self.brand=""
        self.price=34
    def setPrice(self,price):
        self.price=price
    def getPrice(self):
        print(self.price)
   @classmethod
    def changeChargerType(cls): # class method
        cls.chargertype="B-Type"
        print("charger type changed to B")
    @staticmethod
    def info():   #static method
        print("This is laptop class")
hp=laptop()
hp.setPrice(2000)
hp.getPrice()

laptop.changeChargerType()
hp.info()
