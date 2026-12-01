import numpy as np
import example

a = np.array([[1, 2, 1],
              [2, 1, 0],
              [-1, 1, 2]], dtype=np.int32)
b = 10

print(example.multiply(a, int(b)))
print(example.multiply(a.astype(np.float64), float(b)))
