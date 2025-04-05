'''
Want a variable to be readable but never changed?
'''

class ReadOnly:
    def __init__(self, value):
        self.value = value

    def __get__(self, instance, owner):
        return self.value

    def __set__(self, instance, value):
        raise AttributeError("This attribute is read-only")

class App:
    version = ReadOnly("1.0.0")

a = App()
print(a.version)  # 1.0.0
a.version = "2.0.0"  # ❌ Error
