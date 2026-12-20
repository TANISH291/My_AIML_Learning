import time 
import asyncio
from timeit import default_timer as timer

async def run_task(name,seconds):
    print(f"{name} starts at: {timer()} ")
    await asyncio.sleep(seconds)
    print(f"{name} completed at at: {timer()} ")

async def main():
    start=timer()
    await asyncio.gather(
        run_task('Task1',2),
        run_task('Task2',1),
        run_task('Task3',4)
        )
    print(f'\n Total time taken: {timer()-start:.2f}')


asyncio.run(main())