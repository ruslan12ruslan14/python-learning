import torch
import time

size = 4096

a = torch.rand(size, size)
b = torch.rand(size, size)

# Обчислення на процесорі
start = time.perf_counter()

c = a @ b

cpu_time = time.perf_counter() - start

# Перенесення тензорів на відеокарту
a = a.to("cuda")
b = b.to("cuda")

# Прогрів відеокарти
c = a @ b
torch.cuda.synchronize()

# Обчислення на відеокарті
start = time.perf_counter()

c = a @ b
torch.cuda.synchronize()

gpu_time = time.perf_counter() - start

print("CPU:", cpu_time, "секунд")
print("GPU:", gpu_time, "секунд")
print("Прискорення:", cpu_time / gpu_time, "разів")