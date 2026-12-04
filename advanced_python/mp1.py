import multiprocessing

def task():
    print("Process is running")

if __name__ == "__main__":
    p = multiprocessing.Process(target=task)

    p.start()
    p.join()

    print("Process completed")