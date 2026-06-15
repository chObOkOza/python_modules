class GardenError(Exception):
    pass


class PlantError(GardenError):
    pass


class WaterError(GardenError):
    pass


class GardenManager:
    def __init__(self) -> None:
        self.plants: dict[str, dict[str, int]] = {}
        self.water_tank: int = 100

    def add_plant(self, name: str) -> None:
        if not name:
            raise PlantError("Plant name cannot be empty!")
        self.plants[name] = {"water": 5, "sun": 8}
        print(f"Added {name} successfully")

    def water_plants(self) -> None:
        print("Opening watering system")
        try:
            if self.water_tank <= 0:
                raise WaterError("Not enough water in tank!")
            for name in self.plants:
                self.water_tank -= 10
                print(f"Watering {name} - success")
        except WaterError as e:
            print(f"Error: {e}")
        finally:
            print("Closing watering system (cleanup)")

    def check_plant_health(
        self, name: str, water: int, sun: int
    ) -> None:
        if not name:
            raise ValueError("Plant name cannot be empty!")
        if water < 1 or water > 10:
            raise ValueError(f"Water level {water} is too high (max 10)")
        elif water < 1:
            raise ValueError(f"Water level {water} is too low (min 1)")
        if sun > 12:
            raise ValueError(f"Sunlight hours {sun} is too high (max 12)")
        elif sun < 2:
            raise ValueError(f"Sunlight hours {sun} is too low (min 2)")
        self.plants[name] = {"water": water, "sun": sun}
        print(f"{name}: healthy (water: {water}, sun: {sun})")


def test_garden_management() -> None:
    print("=== Garden Management System ===")
    gm = GardenManager()

    print("\nAdding plants to garden...")
    try:
        gm.add_plant("tomato")
    except GardenError as e:
        print(f"Error adding plant: {e}")
    try:
        gm.add_plant("lettuce")
    except GardenError as e:
        print(f"Error adding plant: {e}")
    try:
        gm.add_plant("")
    except GardenError as e:
        print(f"Error adding plant: {e}")

    print("\nWatering plants...")
    gm.water_plants()

    print("\nChecking plant health...")
    try:
        gm.check_plant_health("tomato", 5, 8)
    except ValueError as e:
        print(f"Error checking tomato: {e}")
    try:
        gm.check_plant_health("lettuce", 15, 8)
    except ValueError as e:
        print(f"Error checking lettuce: {e}")

    print("\nTesting error recovery...")
    try:
        raise GardenError("Not enough water in tank")
    except GardenError as e:
        print(f"Caught GardenError: {e}")
    print("System recovered and continuing...")

    print("\nGarden management system test complete!")


if __name__ == "__main__":
    test_garden_management()
