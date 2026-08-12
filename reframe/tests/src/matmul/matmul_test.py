import contextlib
import io

import numpy as np

# known result: [[1,2],[3,4]] @ [[5,6],[7,8]] = [[19,22],[43,50]]
A = np.array([[1, 2], [3, 4]], dtype=np.float64)
B = np.array([[5, 6], [7, 8]], dtype=np.float64)
C = A @ B

expected = np.array([[19, 22], [43, 50]], dtype=np.float64)
ok = np.allclose(C, expected)

blas_config = io.StringIO()
with contextlib.redirect_stdout(blas_config):
    np.show_config()

print(f"MATMUL_OK={ok}")
print(f"BLAS={blas_config.getvalue()!r}")
