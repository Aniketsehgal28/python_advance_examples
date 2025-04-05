'''
instead of doing this
'''

def send_email():
    smtp = SmtpClient()
    smtp.send("Hello!")


'''
do this
'''

def send_email(smtp):
    smtp.send("Hello!")


'''
This makes your code easier to test, extend, and plug into different setups.

'''


'''
Simple Dependency Injection with Interfaces
'''

class EmailSender:
    def send(self, msg: str) -> None:
        print(f"Email: {msg}")

class SMSSender:
    def send(self, msg: str) -> None:
        print(f"SMS: {msg}")

def notify(sender, message: str):
    sender.send(message)

email = EmailSender()
sms = SMSSender()

notify(email, "You've got mail!")
notify(sms, "You've got a text!")



'''
Plugin System Using Abstract Base Classes
'''

from abc import ABC, abstractmethod

class Plugin(ABC):
    @abstractmethod
    def run(self) -> None:
        pass

class HelloPlugin(Plugin):
    def run(self):
        print("Hello from plugin!")

class ByePlugin(Plugin):
    def run(self):
        print("Bye from plugin!")

def execute_plugins(plugins):
    for plugin in plugins:
        plugin.run()

execute_plugins([HelloPlugin(), ByePlugin()])


'''
Dependency Injection with FastAPI
FastAPI has built-in DI:

No need to manually pass db — FastAPI injects it for you!
'''

from fastapi import Depends, FastAPI

app = FastAPI()

def get_db():
    return {"db": "connection"}

@app.get("/")
def read_root(db=Depends(get_db)):
    return {"msg": "Using injected dependency", "db": db}
