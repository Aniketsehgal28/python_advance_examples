''' DSLs (Domain-Specific Languages), which are one 
of the most fun and powerful Python patterns!
you’re writing Python, but it 
feels like a custom language. Frameworks like SQLAlchemy, 
TensorFlow, and Django ORM all feel like their own little 
languages because they're DSLs.


A DSL is a “mini-language” within Python that:
Looks clean and natural to read
Is limited to a specific domain (e.g., querying a DB, designing workflows)
Often uses Python features like operator overloading, method chaining, or custom classes

'''

'''
Let’s build a fake query system like SQLAlchemy:

'''

class Field:
    def __init__(self, name):
        self.name = name

    def __eq__(self, other):
        return f"{self.name} = '{other}'"

    def __gt__(self, other):
        return f"{self.name} > {other}"

class User:
    name = Field("name")
    age = Field("age")

# DSL-like usage
query = (User.name == "Alice") + " AND " + (User.age > 18)
print(query)


'''
Workflow Builder DSL

'''


class Step:
    def __init__(self, name):
        self.name = name

    def then(self, next_step):
        return f"{self.name} → {next_step.name}"

# DSL usage:
download = Step("DownloadFile")
process = Step("ProcessData")

workflow = download.then(process)
print(workflow)  # DownloadFile → ProcessData


'''
TensorFlow Style DSL (Fake Layer Builder)
'''

class Layer:
    def __init__(self, name):
        self.name = name

    def __call__(self, input):
        return f"{self.name}({input})"

conv = Layer("Conv2D")
relu = Layer("ReLU")
fc = Layer("FullyConnected")

model = fc(relu(conv("InputImage")))
print(model)
