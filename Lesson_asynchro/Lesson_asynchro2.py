import threading
import time

def run1():
    for i in range(1,6):
        print(i)
        time.sleep(1)
def run2():
    for i in range(10,16):
        print(i)
        time.sleep(2)
thread1 = threading.Thread(target=run1).start()
thread2 = threading.Thread(target=run2).start()
