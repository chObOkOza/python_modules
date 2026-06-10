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
        return f"{self.name}: {self.get_height()}cm"

    def grow(self, cm):
        self.__height += cm


class FloweringPlant(Plant):
    def __init__(self, name, height, age, color, bloom):
        super().__init__(name, height, age)
        self.color = color
        self.bloom = bloom

    def get_info(self):
        base = super().get_info()
        return f"{base}, {self.color} flowers ({self.bloom})"


class PrizeFlower(FloweringPlant):
    def __init__(self, name, height, age, color, bloom, prize_points):
        super().__init__(name, height, age, color, bloom)
        self.prize_points = prize_points

    def get_info(self):
        base = super().get_info()
        return f"{base} Prize points: {self.prize_points}"


class Garden:
    def __init__(self, name):
        self.name = name
        self.plants = []
        self.total_growth = 0

    def add_plant(self, plant):
        self.plants.append(plant)
        print(f"Added {plant.name} to {self.name}'s garden")

    def display(self):
        print(f"=== {self.name} Garden Report ===")
        print("Plants in garden:")
        for plant in self.plants:
            print(plant.get_info())

    def grow_all(self, cm):
        for plant in self.plants:
            plant.grow(cm)
            self.total_growth += cm


class GardenManager:
    def __init__(self):
        self.gardens = []

    def add_garden(self, garden):
        self.gardens.append(garden)

    @classmethod
    def create_garden_network(cls):
        network = cls()
        network.add_garden(Garden("Alicja"))
        network.add_garden(Garden("Tomasz"))
        return network

    @staticmethod
    def validate_height(h):
        return 0 <= h <= 10000

    class GardenStats:

        def get_something(self, garden):
            prize = 0
            flowering = 0
            regular = 0
            for plant in garden.plants:
                if isinstance(plant, PrizeFlower):
                    prize += 1
                elif isinstance(plant, FloweringPlant):
                    flowering += 1
                else:
                    regular += 1
            return (
                    f"{regular} regular, "
                    f"{flowering} flowering, "
                    f"{prize} prize flowers"
                    )

        def garden_score(self, garden):
            total = 0
            for plant in garden.plants:
                total += plant.get_height()
                if isinstance(plant, PrizeFlower):
                    total += plant.prize_points
            return total

        @staticmethod
        def get_total_growth(garden):
            return garden.total_growth

        @staticmethod
        def count_plants(garden):
            return len(garden.plants)


if __name__ == "__main__":
    warehouse = GardenManager.create_garden_network()
    garden_alicja = warehouse.gardens[0]
    garden_tomasz = warehouse.gardens[1]
    print("=== Garden Manager System Demo ===")
    print()
    garden_alicja.add_plant(Plant("Oak Tree", 100, 0))
    garden_alicja.add_plant(FloweringPlant("Rose", 25, 30, "red", True))
    garden_alicja.add_plant(PrizeFlower(
        "Sunflower", 51, 25, "yellow", True, 10
    ))
    print()
    print("Alice is helping all plants grow")
    for garden in warehouse.gardens:
        for plant in garden.plants:
            growth_amount = 1
            plant.grow(growth_amount)
            garden.total_growth += growth_amount
            print(f"{plant.name} grew {growth_amount}cm")
    garden_alicja.display()
    plants_count = GardenManager.GardenStats.count_plants(garden_alicja)
    growth_total = GardenManager.GardenStats.get_total_growth(garden_alicja)
    print()
    print(f"Plants added: {plants_count}, Total growth: {growth_total}")
    stats = GardenManager.GardenStats()
    types = stats.get_something(garden_alicja)
    print(f"Plant types: {types}")
    alicja_score = stats.garden_score(garden_alicja)
    tomasz_score = stats.garden_score(garden_tomasz)
    print(f"Garden stats: Alice: {alicja_score}, Bob: {tomasz_score}")
    print(f"Total gardens managed: {len(warehouse.gardens)}")
