import torch

n = torch.tensor([10,20,30,40,50])
print(n)

n2 = torch.tensor([
    [1,2,3,4],
    [5,6,7,8],
    [9,10,11,12]
]
)
print(n2.shape)
print(n2.ndim)
print(n2.dtype)
print(n2.numel())

n3 = torch.randint(1, 101, (5,5))
print(n3)

n4 = int(input())
n5 = int(input())
n6 = torch.ones(n4,n5)
print(n6)

n7 = torch.randint(1,100,(4,4))
print(n7[1])
print(n[:,2])
print(n7[3][3])

n8 = torch.rand(3, 64, 64)
print(n8.shape)
print(n8.numel())
print(n8[0])