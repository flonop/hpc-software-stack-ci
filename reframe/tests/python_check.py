import reframe as rfm
import reframe.utility.sanity as sn

@rfm.simple_test
class PythonStackTest(rfm.RunOnlyRegressionTest):
    descr = 'Python stack: imports, numpy correctness, sklearn sanity'
    valid_systems = ['cluster:login', 'cluster:compute']
    valid_prog_environs = ['gnu']
    modules = ['py-numpy', 'py-pandas', 'py-matplotlib', 'py-scikit-learn']
    prerun_cmds = [
        'cat > python_stack_test.py << \'EOF\'',
        'import numpy as np',
        'import pandas as pd',
        'import matplotlib',
        'matplotlib.use("Agg")  # non-interactive backend',
        'from sklearn.linear_model import LinearRegression',
        '# numpy correctness',
        'x = np.array([1.0, 2.0, 3.0])',
        'assert np.allclose(np.sum(x), 6.0), "numpy sum wrong"',
        '# pandas basic',
        'df = pd.DataFrame({"a": [1,2,3], "b": [4,5,6]})',
        'assert df.shape == (3, 2), "pandas shape wrong"',
        '# sklearn basic fit',
        'reg = LinearRegression().fit(x.reshape(-1,1), x * 2)',
        'assert abs(reg.coef_[0] - 2.0) < 0.01, "sklearn fit wrong"',
        'print("ALL_OK")',
        'EOF'
    ]
    executable = 'python3'
    executable_opts = ['python_stack_test.py']

    @sanity_function
    def validate(self):
        return sn.assert_found(r'ALL_OK', self.stdout)
