
'''
🧠 What's happening?
async def makes a function asynchronous.
await tells Python to pause that task and do something 
else in the meantime (instead of blocking like time.sleep).
'''

import asyncio

async def say_hello():
    print("Hello...")
    await asyncio.sleep(1)  # Simulate waiting
    print("...World!")

async def main():
    await say_hello()

asyncio.run(main())