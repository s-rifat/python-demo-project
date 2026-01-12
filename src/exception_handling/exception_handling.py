"""
Exception Handling Demo Module
"""


def demo_exception_handling():
    while True:
        try:
            x = int(input("Please enter a number: "))
            break
        except ValueError:
            print("Oops!  That was no valid number.  Try again...")
        pass


# User-defined exception
class MyCustomError(Exception):
    pass

def demo_exceptions():
    try:
        # 1. Ask user input and convert to integer
        num = int(input("Enter a number: "))
        
        # 2. Check a custom condition
        if num < 0:
            raise MyCustomError("Negative numbers are not allowed!")
        
        # 3. Intentional division by zero to show exception
        if num == 0:
            result = 10 / num  # This will raise ZeroDivisionError
        else:
            result = 10 / num
        
        print(f"Result is: {result}")

    # 4. Catch multiple exceptions
    except ValueError:
        print("Oops! That was not a valid number.")
    except ZeroDivisionError:
        print("Cannot divide by zero!")
    except MyCustomError as e:
        print(f"Custom error caught: {e}")
    except Exception as e:  # Catch-all for any other exceptions
        print(f"Some other error occurred: {e}")
    finally:
        # 5. Cleanup code that always runs
        print("Demo complete, cleanup done!")

# Call the method
demo_exceptions()
