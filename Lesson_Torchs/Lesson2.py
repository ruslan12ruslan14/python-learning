import torch
import random

n1 = int(input())
n2 = int(input())
n3 = int(input())

inputs = torch.Tensor([n1,n2,n3])
weights = torch.rand(3)
bias = random.uniform(-2,5)
res = inputs @ weights + bias
print(res)
