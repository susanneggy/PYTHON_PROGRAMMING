class Dog:
    def sound(self):
        print("Bow bow")

    def eat(self):
        print("dog is eating")

class Cat(Dog):
    def sound(self):
        print("meow meow")

d = Cat()
d.eat()