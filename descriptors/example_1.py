'''A descriptor is any object that implements at least one of these methods:
__get__(self, instance, owner) – called when you access the attribute
__set__(self, instance, value) – called when you assign to it
__delete__(self, instance) – called when you delete it'''


'''
Let’s say you want to make sure that a name attribute is always a str.
'''

class TypedAttribute:
    def __init__(self, expected_type):
        self.expected_type = expected_type
        self.private_name = None

    def __set_name__(self, owner, name):
        self.private_name = "_" + name

    def __get__(self, instance, owner):
        return getattr(instance, self.private_name)

    def __set__(self, instance, value):
        if not isinstance(value, self.expected_type):
            raise TypeError(f"Expected {self.expected_type}")
        setattr(instance, self.private_name, value)

class Person:
    name = TypedAttribute(str)
    age = TypedAttribute(int)

p = Person()
p.name = "Alice"
p.age = 30
print(p.name)  # Alice
p.age = "thirty"  # ❌ Raises TypeError!
