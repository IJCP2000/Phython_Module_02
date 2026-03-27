def input_temperature(temp_str) -> int:
    converted = int(temp_str)
    if converted > 40:
        raise Exception(f"Caught input_temperature error: "
                        f"{converted}°C is too hot for plants (max 40°C)")
    if converted < 0:
        raise Exception(f"Caught input_temperature error: "
                        f"{converted}°C is too cold for plants (min 0°C)")
    return converted


def test_temperature() -> str:
    test_cases = ["25", "abc", "100", "-50"]

    print("=== Garden Temperature ===")
    for item in test_cases:
        print(f"\nInput data is {item!r}")
        try:
            result = input_temperature(item)
            print(f"Temperature is now {result}°C")
        except ValueError:
            print(f"Caught input_temperature error: "
                  f"invalid literal for int() with base 10: {item!r}")
        except Exception as e:
            print(e)

    print("\nAll tests completed - program didn't crash!")


def ft_raise_exception() -> None:
    test_temperature()


if __name__ == "__main__":
    ft_raise_exception()
