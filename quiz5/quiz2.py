import numpy as np

temps = np.array([16.0, -2.5, 21.0, 19.2, -1.0, 17.8])
passed = temps >= 0
mask = temps < 0
temps[mask] = 0

print(temps)
print(temps[passed])
print(temps[mask])
