'''
Let’s implement our own @cached_property.
'''

class CachedProperty:
    def __init__(self, func):
        self.func = func
        self.attr_name = f"_{func.__name__}_cache"

    def __get__(self, instance, owner):
        if not hasattr(instance, self.attr_name):
            value = self.func(instance)
            setattr(instance, self.attr_name, value)
        return getattr(instance, self.attr_name)

class HeavyComputation:
    @CachedProperty
    def result(self):
        print("Calculating...")
        return sum(i * i for i in range(10**6))

obj = HeavyComputation()
print(obj.result)  # Calculates once
print(obj.result)  # Uses cache, no "Calculating..."

