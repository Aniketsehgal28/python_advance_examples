'''
 Typing a Dictionary with Nested Structures
'''

from typing import Dict, List, Union

# A dictionary where each key is a string and value is a list of strings or ints
def process_data(data: Dict[str, List[Union[str, int]]]) -> None:
    for key, values in data.items():
        print(f"{key} → {values}")

process_data({
    "scores": [90, 85, 92],
    "names": ["Alice", "Bob"]
})


'''
TypedDict — for Structured Dicts (like JSON objects)
💡 Use case: APIs that return JSON can be safely typed.
'''

from typing import TypedDict

class User(TypedDict):
    id: int
    name: str
    is_active: bool

def greet(user: User) -> str:
    return f"Hello, {user['name']}!"

greet({"id": 1, "name": "Aanya", "is_active": True})


'''
Literal — Restrict Values
🎯 Use case: When only a few valid values exist.
'''
from typing import Literal

def set_mode(mode: Literal["light", "dark", "auto"]) -> None:
    print(f"Setting mode to {mode}")

set_mode("dark")  # ✅ OK
set_mode("banana")  # ❌ Type checker will complain


'''
Protocol — Duck Typing for Interfaces
Why it's cool: You don’t care what type the object is — only that it behaves like one.
'''

from typing import Protocol

class HasLength(Protocol):
    def __len__(self) -> int: ...

def print_length(obj: HasLength) -> None:
    print(len(obj))

print_length([1, 2, 3])      # ✅ List has __len__
print_length("hello")       # ✅ String too


'''
TypeVar — Generic Functions
Use case: Writing reusable utility functions with flexible types.
'''

from typing import TypeVar, List

T = TypeVar('T')  # T can be any type

def get_first(items: List[T]) -> T:
    return items[0]

get_first([1, 2, 3])       # returns int
get_first(["a", "b", "c"]) # returns str


'''
Function Signatures with Callable
'''

from typing import Callable

def run_func(func: Callable[[int, int], int]) -> int:
    return func(5, 3)

def add(a: int, b: int) -> int:
    return a + b

print(run_func(add))  # 8


'''
Optional and Union
'''

from typing import Optional

def greet(name: Optional[str]) -> str:
    if name:
        return f"Hello, {name}!"
    return "Hello!"

print(greet("Maya"))
print(greet(None))
