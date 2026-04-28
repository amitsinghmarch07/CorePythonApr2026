import time
from contextlib import contextmanager
@contextmanager
def timer():
    start = time.perf_counter()
    try:
        for index in range(100000):
            print(index)
        yield
    finally:
        print(f"time taken {time.perf_counter() - start:.2f} secs")

with timer():
    print("context manager")