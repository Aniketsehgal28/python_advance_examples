

'''
A metaclass is like a class for classes. It lets you change 
how classes are created.
Let’s say you want to auto-uppercase all attributes in a class:
'''


class UppercaseAttributes(type):
    def __new__(cls, name, bases, attrs):
        new_attrs = {}
        for key, val in attrs.items():
            if not key.startswith('__'):
                new_attrs[key.upper()] = val
            else:
                new_attrs[key] = val
        return super().__new__(cls, name, bases, new_attrs)

class MyClass(metaclass=UppercaseAttributes):
    x = 1
    y = 2

print(hasattr(MyClass, 'x'))  # False
print(MyClass.X)  # 1
print(MyClass.Y)  # 2


'''
The metaclass changed your class before it was even created.
'''