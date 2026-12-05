import time
from concurrent.futures import ThreadPoolExecutor

waitTime = 3

def myFunc(x):
    print(f"myFunc started {x}")
    time.sleep(waitTime)
    print(f"exiting myFunc")

def main():

    with ThreadPoolExecutor(max_workers=5) as executor:
        print(f"Submitting tasks to ThreadPoolExecutor")

        start = time.perf_counter()

        future1 = executor.submit(myFunc, 1)
        future2 = executor.submit(myFunc, 2)

        future1.result()
        future2.result()

        elapsed = time.perf_counter() - start

        print(f"Tasks exited, exec time {elapsed}")

        if elapsed < 2 * waitTime:
            print(f"Concurrency worked waitTime {waitTime}")


if __name__ == "__main__":
    main()
