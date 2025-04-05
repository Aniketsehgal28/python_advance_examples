'''
Let’s write a decorator that logs parameter 
names and values using the inspect module.
'''

import inspect
from functools import wraps

def log_args(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        sig = inspect.signature(func)
        bound = sig.bind(*args, **kwargs)
        bound.apply_defaults()
        print(f"[LOG] Calling {func.__name__} with:")
        for name, val in bound.arguments.items():
            print(f"  {name} = {val}")
        return func(*args, **kwargs)
    return wrapper

@log_args
def greet(name, age=30):
    print(f"Hi, I’m {name} and I’m {age}.")

greet("Alice")
