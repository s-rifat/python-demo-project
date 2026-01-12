from math_utils.fibo import fib, fib2
from exception_handling.exception_handling import demo_exception_handling

def main():
    print("Hello, Python project!")
    
    # Call exception handling demo
    demo_exception_handling()
    
    # Fibonacci examples
    fib(1000)
    print(fib2(1000))
    fib3 = fib2
    print(fib3(500))

if __name__ == "__main__":
    main()