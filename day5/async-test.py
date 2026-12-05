import asyncio
import time

waitTime = 5

async def myFunc(x):
    print(f"myFunc started: {x}")
    await asyncio.sleep(waitTime)
    print(f"myFunc exiting: {x}")

async def main():
    print(f"Starting main")

    start = time.perf_counter()

    task1 = asyncio.create_task(myFunc(1))
    task2 = asyncio.create_task(myFunc(2))

    print(f"await in main")
    await task1
    await task2
    elapsed = time.perf_counter() - start
    print(f"await done in main, exec time {elapsed}")

    if elapsed < 2 * waitTime:
        print(f"waitTime = {waitTime} so concurrency worked")

    print(f"type of task1 object is {type(task1)}")

if __name__ == "__main__":
    asyncio.run(main())
