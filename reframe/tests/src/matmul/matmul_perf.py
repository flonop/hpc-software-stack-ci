import numpy as np
import time

N = 2000
A = np.random.rand(N, N)
B = np.random.rand(N, N)

# warmup
C = A @ B

start = time.perf_counter()
for _ in range(3):
    C = A @ B

elapsed = (time.perf_counter() - start) / 3
gflops = (2 * N**3) / elapsed / 1e9

print(f"GFLOPS={gflops:.2f}")
print(f"TIME={elapsed:.3f}")
