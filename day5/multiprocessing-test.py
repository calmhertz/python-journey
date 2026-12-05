import time
import os
from concurrent.futures import ProcessPoolExecutor

waitTime = 3

def myFunc(x):

    pid = os.getpid()
    print(f"Entering myFunc pid = {pid}")

    time.sleep(waitTime)

    print(f"Exiting myFunc x = {x}")


def main():

    start = time.perf_counter()

    with ProcessPoolExecutor(max_workers=4) as executor:

        future1 = executor.submit(myFunc, 1)
        future2 = executor.submit(myFunc, 2)

    elapsed = time.perf_counter() - start

    if elapsed < 2 * waitTime:
        print(f"Parallelism worked waitTime = {waitTime} elapsed={elapsed}")


if __name__ == "__main__":
    main()

