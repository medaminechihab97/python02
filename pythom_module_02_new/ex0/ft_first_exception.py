def input_temperature(temp_str: str) -> int | None:
    temp = int(temp_str)
    return temp


def test_temperature() -> None:
    print("=== Garden Temperature Checker===\n")
    test_values = ["25", "abc"]
    for value in test_values:
        try:
            print(f"Input data is '{value}'")
            result = input_temperature(value)
            if result is not None:
                print(f"Temperature is now {result}°C\n")
        except ValueError as e:
            print(f"Caught input_temperature error: {e}\n")

    print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    test_temperature()
