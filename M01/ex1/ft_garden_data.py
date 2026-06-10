if __name__ == "__main__":
    class Plant:
        name = ""
        height = 0
        age = 0

        def introduce(self):
            print(
                f"My name is: {self.name}, "
                f"{self.height} cm, "
                f"{self.age} days old"
            )

    print("=== Garden Plant Registry ===")

    r1 = Plant()
    r1.name = "Rose"
    r1.height = 25
    r1.age = 30
    r1.introduce()

    r2 = Plant()
    r2.name = "Sunflower"
    r2.height = 80
    r2.age = 45
    r2.introduce()

    r3 = Plant()
    r3.name = "Cactus"
    r3.height = 15
    r3.age = 120
    r3.introduce()
