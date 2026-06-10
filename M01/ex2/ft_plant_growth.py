if __name__ == "__main__":
    class Plant:
        name = ""
        height = 0
        age = 0

        def grow(self, cm):
            self.height += cm

        def age_plant(self, days):
            self.age += days

        def get_info(self):
            print(f"{self.name}: {self.height}cm, {self.age} days old")

    r1 = Plant()
    r1.name = "Rose"
    r1.height = 25
    r1.age = 30

    print("=== Day 1 ===")
    r1.get_info()
    start_height = r1.height

    r1.grow(6)
    r1.age_plant(6)

    print("=== Day 7 ===")
    r1.get_info()
    print(f"Growth this week: +{r1.height - start_height}cm")
