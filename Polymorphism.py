"""The word polymorphism means havig many forms. In programming, polymorphism means the
same function name( but different signtures) being used for different types.
The key difference is the data types and number of arugments used in function."""

class Animal():
    def sound(self):
        print("Animal makes sound")
class Dog(Animal):
    def sound(self):
        print("Dog Barks")
d1=Dog()
d1.sound()
