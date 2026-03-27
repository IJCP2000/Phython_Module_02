def input_temperature(temp_str) -> int:
    return int(temp_str)


def test_temperature() -> str:
    test_cases = ["25", "abc"]

    print("=== Garden Temperature ===")
    for item in test_cases:
        print(f"\nInput data is {item!r}")
        try:
            result = input_temperature(item)
            print(f"Temperature is now {result}°C")
        except ValueError:
            print(f"Caught input_temperature error: "
                  f"invalid literal for int() with base 10: {item!r}")
    print("\nAll tests completed - program didn't crash!")


def ft_first_exception() -> None:
    test_temperature()


if __name__ == "__main__":
    ft_first_exception()
