if __name__ == "__main__":
    class Plant:
        def __init__(self, name, height, age):
            self.name = name
            self.height = height
            self.age = age

        def displayplants(self):
            print(f"Created: {self.name} ({self.height}cm, {self.age} days)")

    r1 = Plant("Rose", 25, 30)
    r2 = Plant("Oak", 200, 365)
    r3 = Plant("Cactus", 5, 90)
    r4 = Plant("Sunflower", 80, 45)
    r5 = Plant("Fern", 15, 120)

    r1.displayplants()
    r2.displayplants()
    r3.displayplants()
    r4.displayplants()
    r5.displayplants()
