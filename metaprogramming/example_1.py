"""
You can use type() to create classes on the fly. Yes, type() 
isn’t just for checking types — it’s also a class factory.


TYPICAL WAY ->

```
class MyDynamicClass:
    name = "Metaprogrammer"
    def greet(self):
        return f"Hello from {self.name}"

```
 
But you built it at runtime. 🤯

"""

# Create a class dynamically
def greet(self):
    return f"Hello from {self.name}"

MyDynamicClass = type(
    "MyDynamicClass",
    (object,),  # Base classes
    {
        "name": "Metaprogrammer",
        "greet": greet
    }
)

obj = MyDynamicClass()
print(obj.greet())  # Output: Hello from Metaprogrammer


