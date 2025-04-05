
'''
🔥 All downloads start at the same time!
They wait (asynchronously), and Python switches between them efficiently.
'''

import asyncio

async def download_file(file_id):
    print(f"Starting download: file {file_id}")
    await asyncio.sleep(2)
    print(f"Finished download: file {file_id}")

async def main():
    tasks = [download_file(i) for i in range(5)]
    await asyncio.gather(*tasks)

asyncio.run(main())
