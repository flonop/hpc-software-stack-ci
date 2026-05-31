import numpy as np
import ctypes
import ctypes.util

blas = ctypes.util.find_library("openblas")
print(f"BLAS_LIB={blas}")

A = np.array([[1.0, 2.0], [3.0, 4.0]])
B = np.array([[5.0, 6.0], [7.0, 8.0]])

C = np.dot(A, B)

expected = np.array([[19.0, 22.0],
                     [43.0, 50.0]])

ok = np.allclose(C, expected)

print(f"DGEMM_OK={ok}")
