'''
You can track when someone reads or writes a value. 
Great for debugging, audit logs, etc.
'''

class LoggedAttribute:
    def __init__(self, default=None):
        self.value = default

    def __get__(self, instance, owner):
        print(f"[LOG] Getting value: {self.value}")
        return self.value

    def __set__(self, instance, value):
        print(f"[LOG] Setting value to: {value}")
        self.value = value

class Config:
    debug = LoggedAttribute(False)

c = Config()
c.debug = True  # [LOG] Setting value to: True
print(c.debug)  # [LOG] Getting value: True
