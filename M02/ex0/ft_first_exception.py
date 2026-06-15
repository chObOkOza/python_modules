def check_temperature(temp_str: str) -> int | None:

    try:
        temp = int(temp_str)
    except ValueError:
        print(f"Error: '{temp_str}' is not a valid number")
        return None
    if temp < 0:
        print(f"Error: '{temp}' is too cold for plants (min 0\u00b0C)")
    elif temp > 40:
        print(f"Error: '{temp}' is too hot for plants (max 40\u00b0C)")
    else:
        return temp


def test_temperatue_input() -> None:

    print("=== Garden Temperature Checker ===")
    tests = ["25", "abc", "100", "-50"]
    for element in tests:
        print(f"Testing temperature: {element}")
        wynik = check_temperature(element)
        if wynik is not None:
            print(f"Temperature {wynik}\u00b0C is perfect for plants!")
        print()

    print("All tests completed - program didn't crash!")


if __name__ == "__main__":

    test_temperatue_input()
