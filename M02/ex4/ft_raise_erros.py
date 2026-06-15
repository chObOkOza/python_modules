def check_plant_health(plant_name: str, water_level: int, sunlight_hours: int) -> str:
    if not plant_name:
        raise ValueError("Plant name cannot be empty!")
    if water_level < 1 or water_level > 10:
        raise ValueError("Water level {water_level} is out of range (1-10)")
    if sunlight_hours < 2 or sunlight_hours > 12:
        raise ValueError("Sunlight hours {sunlight_hours} is out of range (2-12")
    return f"Plant '{plant_name} is healthy!'"


def test_plant_checks() -> None:
    print("=== GArden Plant Health Checker ===")

    print("\nTesting good values...")
    try:
        msg = check_plant_health("tomato", 5, 8)
        print(msg)
    except ValueError as e:
        print(f"Error: {e}")

    print("\nTesting empty plant name...")
    try:
        check_plant_health("", 5, 8)
    except ValueError as e:
        print(f"Error: {e}")

    print("\nTesting bad water level...")
    try:
        check_plant_health("lettuce", 15, 8)
    except ValueError as e:
        print(f"Error: {e}")

    print("\nTesting bad sunlight hours...")
    try:
        check_plant_health("carrots", 5, 0)
    except ValueError as e:
        print(f"Error: {e}")

    print("\nAll error rasing test completed")


if __name__ == "__main__":
    test_plant_checks()
