# q5_threads_demo.py
import threading
import time

def worker(name):
    for i in range(1, 6):
        print(f"{name}: {i}")
        time.sleep(1)

if __name__ == "__main__":
    threads = []

    # Create and start 3 threads
    for n in range(3):
        t = threading.Thread(target=worker, args=(f"Thread-{n+1}",))
        threads.append(t)
        t.start()

    # Wait for all threads to complete
    for t in threads:
        t.join()

    print("All threads complete.")
