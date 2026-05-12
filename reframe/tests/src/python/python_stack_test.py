import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")  # non-interactive backend
from sklearn.linear_model import LinearRegression

# numpy correctness
x = np.array([1.0, 2.0, 3.0])
assert np.allclose(np.sum(x), 6.0), "numpy sum wrong"

# pandas basic
df = pd.DataFrame({"a": [1, 2, 3], "b": [4, 5, 6]})
assert df.shape == (3, 2), "pandas shape wrong"

# sklearn basic fit
reg = LinearRegression().fit(x.reshape(-1, 1), x * 2)
assert abs(reg.coef_[0] - 2.0) < 0.01, "sklearn fit wrong"

print("ALL_OK")
