'''
Each line is a bytecode instruction that Python will run — 
like LOAD_CONST, RETURN_VALUE.

'''

import dis

def greet(name):
    return f"Hello, {name}!"

dis.dis(greet)


'''
Let’s compare two functions to see how Python optimizes bytecode.


You’ll notice:
add_direct() is shorter: Python precomputes constants.
add_variables() needs extra steps: STORE_FAST, LOAD_FAST.
This shows how Python optimizes code internally.


'''

def add_direct():
    return 2 + 3

def add_variables():
    a = 2
    b = 3
    return a + b

dis.dis(add_direct)
dis.dis(add_variables)





'''
Why Should You Care?

Benefit	Why It Matters
Debugging	Understand what Python is really doing
Performance	Spot unoptimized code paths
Security	Tools like pyarmor protect bytecode for closed-source delivery
Compilers	Tools like Numba, Cython, and mypyc leverage bytecode logic

'''