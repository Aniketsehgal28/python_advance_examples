'''Circular Reference (Python can't detect with just reference counting)'''

class A:
    def __init__(self):
        self.b = None

class B:
    def __init__(self):
        self.a = None

a = A()
b = B()
a.b = b
b.a = a

del a
del b  # 🤔 Still not deleted because they point to each other


'''
This creates a cycle: A ➡️ B ➡️ A
Python’s cyclic garbage collector is needed here.
'''