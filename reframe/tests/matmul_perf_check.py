import reframe as rfm
import reframe.utility.sanity as sn
import reframe.utility.sanity as sn

@rfm.simple_test
class MatmulPerformanceTest(rfm.RunOnlyRegressionTest):
    descr = 'numpy matrix multiply: performance threshold on large matrix'
    valid_systems = ['cluster:compute']   # compute only — login node is shared
    valid_prog_environs = ['gnu']
    # modules = ['py-numpy']
    prerun_cmds = [
        'cat > matmul_perf.py << \'EOF\'',
        'import numpy as np',
        'import time',
        'N = 2000',
        'A = np.random.rand(N, N)',
        'B = np.random.rand(N, N)',
        '# warmup',
        'C = A @ B',
        'start = time.perf_counter()',
        'for _ in range(3):',
        '    C = A @ B',
        'elapsed = (time.perf_counter() - start) / 3',
        'gflops = (2 * N**3) / elapsed / 1e9',
        'print(f"GFLOPS={gflops:.2f}")',
        'print(f"TIME={elapsed:.3f}")',
        'EOF'
    ]
    executable = 'python3'
    executable_opts = ['matmul_perf.py']

    # Sanity: ran and produced output
    @sanity_function
    def validate(self):
        return sn.assert_found(r'GFLOPS=', self.stdout)

    # Performance: extract GFLOPS and check it stays above threshold
    @performance_function('GFLOPS')
    def gflops(self):
        return sn.extractsingle(r'GFLOPS=(\S+)', self.stdout, 1, float)

    reference = {
        'cluster:compute': {
            'gflops': (5.0, -0.5, None, 'GFLOPS'),  # min 5 GFLOPS, -50% tolerance
        }
    }
