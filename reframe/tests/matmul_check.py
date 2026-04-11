import reframe as rfm
import reframe.utility.sanity as sn

@rfm.simple_test
class MatmulCorrectnessTest(rfm.RunOnlyRegressionTest):
    descr = 'numpy matrix multiply: correctness and BLAS sanity'
    valid_systems = ['cluster:login', 'cluster:compute']
    valid_prog_environs = ['gnu']
    # modules = ['py-numpy']
    prerun_cmds = [
        'cat > matmul_test.py << \'EOF\'',
        'import numpy as np',
        '# known result: [[1,2],[3,4]] @ [[5,6],[7,8]] = [[19,22],[43,50]]',
        'A = np.array([[1,2],[3,4]], dtype=np.float64)',
        'B = np.array([[5,6],[7,8]], dtype=np.float64)',
        'C = A @ B',
        'expected = np.array([[19,22],[43,50]], dtype=np.float64)',
        'ok = np.allclose(C, expected)',
        'print(f"MATMUL_OK={ok}")',
        'print(f"BLAS={np.show_config()}")',
        'EOF'
    ]
    executable = 'python3'
    executable_opts = ['matmul_test.py']

    @sanity_function
    def validate(self):
        return sn.assert_found(r'MATMUL_OK=True', self.stdout)
