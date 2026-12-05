import threading
import time

is_alive = True

def ai():
    global is_alive
    time.sleep(10)
    is_alive = False
    print("Фото")

thread1 = threading.Thread(target=ai)
thread1.start()
while is_alive:
    print("Progress")
    time.sleep(1)