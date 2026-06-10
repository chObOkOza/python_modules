if __name__ == "__main__":
    class Plant:
        def __init__(self, name):
            self.name = name
            self.__height = 0
            self.__age = 0

        def get_height(self):
            return self.__height

        def set_height(self, cm):
            if cm < 0:
                print("Security: Negative height rejected")
            else:
                self.__height = cm
                print(f"Height updated: {cm}cm [OK]")

        def get_age(self):
            return self.__age

        def set_age(self, days):
            if days < 0:
                print("Security: Negative are rejected")
            else:
                self.__age = days
                print(f"Age updated: {days} days [OK]")

    print("=== Garden Security System ===")
    r1 = Plant("Rose")
    print(f"Plant created: {r1.name}")
    r1.set_height(25)
    r1.set_age(20)
    print("Invalid operation attempted: height -5cm [REJECTED]")
    r1.set_height(-5)
    print(
        f"Current plant: {r1.name} ({r1.get_height()}cm, {r1.get_age()} days)"
    )
