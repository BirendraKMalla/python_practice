import multiprocessing
import time

def task():
    time.sleep(2)

if __name__ == "__main__":
    p = multiprocessing.Process(target=task)

    p.start()

    print(p.is_alive())

    p.join()

    print(p.is_alive())