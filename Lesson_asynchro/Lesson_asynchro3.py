import threading
import time
import random

def run1(n,s):
    print(f"{n} Завантажується")
    time.sleep(s)
    print(f"Файл {n} Завантажився")
th1 = threading.Thread(target=run1,args=("file1",random.randint(10,20)))
th2 = threading.Thread(target=run1,args=("file2",random.randint(10,20)))
th3 = threading.Thread(target=run1,args=("file3",random.randint(10,20)))

th1.start()
th2.start()
th3.start()

th1.join()
th2.join()
th3.join()
print("Кінець")