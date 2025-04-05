'''Fetch 5 Websites at the Same Time'''

import asyncio
import aiohttp

async def fetch(url):
    async with aiohttp.ClientSession() as session:
        async with session.get(url) as response:
            print(f"{url}: {response.status}")
            return await response.text()

async def main():
    urls = [
        "https://example.com",
        "https://httpbin.org/get",
        "https://python.org",
        "https://github.com",
        "https://openai.com"
    ]
    tasks = [fetch(url) for url in urls]
    await asyncio.gather(*tasks)

asyncio.run(main())

'''
We're using aiohttp, a library built to work with asyncio for fast, async HTTP requests.
'''