import threading
import time

def run():
    time.sleep(3)
    print("Завдання виконано")
threading.Thread(target=run).start()
print("progress")
