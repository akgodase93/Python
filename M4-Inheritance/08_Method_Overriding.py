#Method overriding --> child class replaces the inherited method's behaviour with its own implementation.

print("Method Overriding")

print("\n#1. Basic example without super() method")

class Animal:
    def sound(self):
        print("Animal can make different sounds")

class Dog(Animal):
    def sound(self):
        print("Dog barks")      

animal=Animal() #we can access parent sound() method by creating object of parent class
animal.sound()

dog=Dog()
dog.sound() #existing sound() method of Animal parent class gets overrriden with Dog child class

print("\n#2. Basic example with super() method")

class Tiger(Animal):
    def sound(self):
        super().sound()     #accessing parent method() using super()
        print("Tiger roars..")
tiger=Tiger()
tiger.sound()