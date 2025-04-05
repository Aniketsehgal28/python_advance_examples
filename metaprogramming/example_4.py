'''
Ever used Django, Flask, or Pydantic and wondered 
how classes magically get picked up?
Let’s build a metaclass that registers every subclass in a registry.
'''

registry = {}

class AutoRegister(type):
    def __init__(cls, name, bases, dct):
        super().__init__(name, bases, dct)
        if name != "Base":
            registry[name] = cls

class Base(metaclass=AutoRegister):
    pass

class PluginA(Base):
    pass

class PluginB(Base):
    pass

print(registry)
# Output: {'PluginA': <class '__main__.PluginA'>, 'PluginB': <class '__main__.PluginB'>}
