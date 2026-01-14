from datetime import datetime
def decorator(func):
    def wrapper():
        print("Something is happening before the function is called.")
        func()
        print("Something is happening after the function is called.")
    return wrapper

def say_whee():
    print("Whee!")

say_whee = decorator(say_whee)
# say_whee()

def not_during_the_night(func):
    def wrapper():
        if 7 <= datetime.now().hour < 22:
            print("The neighbors are awake")
            func()
        else:
            print("The neighbors are asleep")
            pass  # Hush, the neighbors are asleep
    return wrapper

say_whee = not_during_the_night(say_whee)
say_whee()