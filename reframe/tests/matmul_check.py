import reframe as rfm
import reframe.utility.sanity as sn

@rfm.simple_test
class MatmulCorrectnessTest(rfm.RunOnlyRegressionTest):
    descr = 'numpy matrix multiply: correctness and BLAS sanity'
    valid_systems = ['cluster:login']
    valid_prog_environs = ['gnu']
    sourcesdir = 'src/matmul'
    executable = 'python3'
    executable_opts = ['matmul_test.py']

    @sanity_function
    def validate(self):
        return sn.assert_found(r'MATMUL_OK=True', self.stdout)
