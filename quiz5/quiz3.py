import numpy as np

m = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90],
])

print(m)
print(m[:, 0])
print(m[1:, 1:])

n = m * 2
print(n)
print(n.sum())