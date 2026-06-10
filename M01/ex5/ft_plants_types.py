class Plant:
    def __init__(self, name, height, age):
        self.name = name
        self.__height = height
        self.__age = age

    def get_height(self):
        return self.__height

    def get_age(self):
        return self.__age

    def get_info(self):
        print(f"{self.name}: {self.get_height()}cm, {self.get_age()} days")


class Flower(Plant):
    def __init__(self, name, height, age, color, bloom):
        super().__init__(name, height, age)
        self.color = color
        self.bloom = bloom

    def get_info(self):
        print(
            f"{self.name} ({self.__class__.__name__}): "
            f"{self.get_height()}cm, {self.get_age()} days old, "
            f"{self.color} color"
        )
        print(f"{self.name} is blooming {self.bloom}\n")


class Tree(Plant):
    def __init__(self, name, height, age, trunkdiameter, shade_area):
        super().__init__(name, height, age)
        self.trunkdiameter = trunkdiameter
        self.shade_area = shade_area

    def get_info(self):
        print(
            f"{self.name} ({self.__class__.__name__}): "
            f"{self.get_height()}cm, {self.get_age()} days old, "
            f"{self.trunkdiameter}cm trunk"
        )
        print(
            f"{self.name} produces {self.shade_area} sq meters of shade"
        )
        print()


class Vegetable(Plant):
    def __init__(self, name, height, age, harvestseason, nutrition_value):
        super().__init__(name, height, age)
        self.harvestseason = harvestseason
        self.nutrition_value = nutrition_value

    def get_info(self):
        print(
            f"{self.name} ({self.__class__.__name__}): "
            f"{self.get_height()}cm, {self.get_age()} days old, "
            f"{self.harvestseason} harvest"
        )
        print(f"{self.name} is rich in vitamin {self.nutrition_value}\n")


if __name__ == "__main__":
    r1 = Flower("Rose", 25, 30, "red", "beautifully")
    r2 = Tree("Oak", 500, 1825, 50, 78)
    r3 = Vegetable("Tomato", 80, 90, "summer", "C")

    r1.get_info()
    r2.get_info()
    r3.get_info()
