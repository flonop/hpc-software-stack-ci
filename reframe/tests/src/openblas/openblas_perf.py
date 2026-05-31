import numpy as np
import time

N = 4000

A = np.random.rand(N, N)
B = np.random.rand(N, N)

C = np.dot(A, B)

start = time.perf_counter()

for _ in range(3):
    C = np.dot(A, B)

elapsed = (time.perf_counter() - start) / 3
gflops = (2 * N**3) / elapsed / 1e9

print(f"GFLOPS={gflops:.2f}")
