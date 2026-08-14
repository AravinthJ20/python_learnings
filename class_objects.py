class goa:
    name=""
    drink=""
    def party(self):
        print("Lets Pary.....")
    def beach(self):
        print("Enjoying the beach")
ramesh=goa()
suresh=goa()

ramesh.name="Ramesh"
ramesh.drink="Yes"

suresh.name="Suresh"
suresh.drink="No"


print(ramesh.name)
print('drink',ramesh.drink)
print(suresh.name)
print('drink',suresh.drink)
ramesh.party()
suresh.beach()
