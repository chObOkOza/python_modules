def garden_operations(op: str):
    if op == "bad_int":
        int("abc")
    elif op == "div_zero":
        1 / 0
    elif op == "no_file":
        open("missing.txt")
    elif op == "bad_key":
        {"a": 1}["misssing_plant"]


def test_error_types() -> None:
    print("=== Garden Error Types demo ===\n")
    print("Testing ValueError...")
    try:
        garden_operations("bad_int")
    except ValueError as e:
        print(f"Caught ValueError: {e}\n")

    print("Testing ZeroDivisionError")
    try:
        garden_operations("div_zero")
    except ZeroDivisionError as e:
        print(f"Caught ZeroDivisionError: {e}\n")

    print("Testing FileNotFoundError")
    try:
        garden_operations("no_file")
    except FileNotFoundError as e:
        print(f"Caught FileNotFoundError: No such file '{e.filename}'\n")

    print("Testing KeyEreor")
    try:
        garden_operations("bad_key")
    except KeyError as e:
        print(f"Caught KeyError: {e}\n")

    print("Testing multiple errors together...")
    try:
        garden_operations("bad_int")
    except (ValueError, ZeroDivisionError):
        print("Caught a error but program continues!\n")

    print("All errors types tested successfully")


if __name__ == "__main__":
    test_error_types()
