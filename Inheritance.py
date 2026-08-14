class grandpa():
    def phone(self):
        print("grandpa phone")
class dad(grandpa):
    def money(self):
        print("Dads Money")
class son(dad):
    def laptop(self):
        print("Sons laptop")


ram=son()
ram.laptop()
ram.money()

d1=dad()
d1.phone()
