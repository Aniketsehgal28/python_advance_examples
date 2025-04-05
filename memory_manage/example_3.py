'''
Forcing Grabage Collection
'''

import gc

# Turn on GC debug to see cleanup
gc.set_debug(gc.DEBUG_LEAK)

class Node:
    def __init__(self):
        self.other = None

def create_cycle():
    n1 = Node()
    n2 = Node()
    n1.other = n2
    n2.other = n1

create_cycle()

print("Collecting...")
gc.collect()


'''
When gc.collect() runs, it finds the cycle and cleans it up. Otherwise, 
that memory just sits there.

'''


'''
SUMMARY -> 

Python deletes objects with 0 references
Circular references are collected by the garbage collector
You can manually trigger GC with gc.collect()
Use tools like tracemalloc, gc, objgraph to debug leaks

'''