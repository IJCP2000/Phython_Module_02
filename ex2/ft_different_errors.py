def garden_operations(operation_number):
    operation_number = int(operation_number)
    if operation_number == 0:
        int("abc")
    elif operation_number == 1:
        1 / 0
    elif operation_number == 2:
        open("/non/existent/file")
    elif operation_number == 3:
        "flower" + 4


def test_error_types() -> str:
    test_cases = ["0", "1", "2", "3", "4"]

    print("=== Garden Error Types Demo ===")

    for item in test_cases:
        print(f"Testing operation {item}...")
        try:
            garden_operations(item)
            print("Operation completed successfully")

        except ValueError as a:
            print(f"Caught ValueError: {a}")

        except ZeroDivisionError as a:
            print(f"Caught ZeroDivisionError: {a}")

        except FileNotFoundError as a:
            print(f"Caught FileNotFoundError: {a}")

        except TypeError as a:
            print(f"Caught TypeError: {a}")

    print("\nAll error types tested successfully!")


if __name__ == "__main__":
    test_error_types()
