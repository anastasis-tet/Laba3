class Animal:
    def __init__(self, name: str):
        self.name = name

    def sound(self):
        print("Animal sound")

class Dog(Animal):
    def sound(self):
        print(f"{self.name} barks")


dog = Dog("Zara")
dog.sound()