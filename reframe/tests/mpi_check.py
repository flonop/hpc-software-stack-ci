import reframe as rfm
import reframe.utility.sanity as sn

@rfm.simple_test
class MpiTest(rfm.RegressionTest):
    descr = 'e4s mpi suite'
    valid_systems = ['cluster:compute']
    valid_prog_environs = ['gnu-mpi']
    build_system = 'Make'
    sourcesdir = 'src/e4s/mpich/'
    executable = './run.sh'

    def __init__(self):
        self.build_system.cc = 'mpicc'

    @sanity_function
    def validate(self):
        return sn.all([
            sn.assert_found(r'PASSED', self.stdout),
            sn.assert_not_found(r'FAILED', self.stdout),
            sn.assert_eq(sn.count(sn.findall(r'PASSED', self.stdout)), 4),
    ])
