import reframe as rfm
import reframe.utility.sanity as sn

@rfm.simple_test
class OpenBLASCorrectnessTest(rfm.RunOnlyRegressionTest):
    descr = 'openblas: correctness via numpy DGEMM'
    valid_systems = ['ants:compute']
    valid_prog_environs = ['gnu-openblas']
    sourcesdir = 'src/openblas'
    executable = 'python3'
    executable_opts = ['openblas_test.py']

    @sanity_function
    def validate(self):
        return sn.all([
            sn.assert_found(r'DGEMM_OK=True', self.stdout),
        ])


@rfm.simple_test
class OpenBLASPerformanceTest(rfm.RunOnlyRegressionTest):
    descr = 'openblas: DGEMM performance (GFLOPS)'
    valid_systems = ['ants:compute']
    valid_prog_environs = ['gnu-openblas']
    sourcesdir = 'src/openblas'
    executable = 'python3'
    executable_opts = ['openblas_perf.py']

    @sanity_function
    def validate(self):
        return sn.assert_found(r'GFLOPS=', self.stdout)

    @performance_function('GFLOPS')
    def gflops(self):
        return sn.extractsingle(r'GFLOPS=(\S+)', self.stdout, 1, float)

    reference = {
        'ants:compute': {
            'gflops': (22.82, -0.20, None, 'GFLOPS')
        }
    }
