from decoratorTemplate import timer, debug, slow_down, count_calls
import math

@timer
def waste_some_time(num_times):
    for _ in range(num_times):
        sum([number**2 for number in range(10_000)])


#print(waste_some_time(100000))

@debug
def make_greeting(name, age=None):
    if age is None:
        return f"Howdy {name}!"
    else:
        return f"Whoa {name}! {age} already, you're growing up!"


print(make_greeting("Benjamin"))


#math.factorial = debug(math.factorial)

def approximate_e(terms=18):
    return sum(1 / math.factorial(n) for n in range(terms))
    
print(approximate_e(terms=5))

@slow_down
def countdown(from_number):
    if from_number < 1:
        print("Liftoff!")
    else:
        print(from_number)
        countdown(from_number - 1)

countdown(3)

@count_calls
def hello():
    print("Hello")


@count_calls
def add(a, b):
    return a + b


hello()
hello()

print(add(2, 3))
print(add(5, 7))