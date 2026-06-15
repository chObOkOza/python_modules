class GardenError(Exception):
    pass


class PlantError(GardenError):
    pass


class WaterError(GardenError):
    pass


def check_plant(name: str) -> None:
    if name == "tomato":
        raise PlantError("The tomato plant is wilting!")
    print(f"Plant {name} is healthy!")


def check_water(level: int) -> None:
    if level < 3:
        raise WaterError("Not enough water in the tank!")
    print(f"Water level {level} is sufficient!")


def test_error_types() -> None:
    print("=== Custom Garden Error ===")
    print("Testing PlantError...")
    try:
        check_plant("tomato")
    except PlantError as e:
        print(f"Caught PlantError: {e}\n")

    print("Testing WaterError...")
    try:
        check_water(1)
    except WaterError as e:
        print(f"Caught WaterError: {e}\n")

    print("Testing catching all garden errors...")
    for func in [lambda: check_plant("tomato"), lambda: check_water(1)]:
        try:
            func()
        except GardenError as e:
            print(f"Caught a garden error: {e}\n")

    print("All custom error types work correctly!")


if __name__ == "__main__":
    test_error_types()
