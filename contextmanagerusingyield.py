import time
from contextlib import contextmanager
@contextmanager
def timer():
    start = time.perf_counter()
    try:
        for _ in range(1000):
            ...
        yield
    finally:
        print(f"time taken {time.perf_counter() - start:.2f} secs")

timer()