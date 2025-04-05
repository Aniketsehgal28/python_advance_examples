import dis

def add_direct():
    return 2 + 3

def add_variables():
    a = 2
    b = 3
    return a + b

dis.dis(add_direct)
print("--------------")
dis.dis(add_variables)