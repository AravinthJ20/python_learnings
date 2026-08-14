class phone():
    chargertype="C-Type" #class variable
    def __init__(self,brand,price):
        self.brand=brand;#instance variable
        self.price=price#instance variable
    def display(self):
        print("Brand:",self.brand)
        print("Price:",self.price)
        print("ChargerType",self.chargertype)
phone.chargertype="B-Type"

samsung=phone("Samsung","10000")
samsung.display()

redmi=phone("Redmi","5000")
redmi.display()

google=phone("Pixel","5000")
google.display()
