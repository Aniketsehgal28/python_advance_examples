'''Python uses:
Reference counting (every object has a count of how many things point to it)
Garbage Collection (GC) (to clean up circular references)
When an object has no references pointing to it, Python deletes it — automatically.
But if two objects point to each other, they form a cycle, and Python's 
regular reference counting won't catch it.'''


import sys

class Demo:
    pass

obj = Demo()
print(sys.getrefcount(obj))  # Outputs something like 2

del obj  # Reference count goes to 0 => Python deletes it