import reframe as rfm
import reframe.utility.sanity as sn

@rfm.simple_test
class MpiHelloTest(rfm.RegressionTest):
    descr = 'MPI: all ranks launch and reduce correctly'
    valid_systems = ['cluster:compute']
    valid_prog_environs = ['gnu']
    modules = ['mpich/4.0.2-ogro7lx']
    num_tasks = 4
    build_system = 'SingleSource'
    sourcepath = 'mpi_test.c'

    def __init__(self):
        self.build_system.cc = 'mpicc'

    @sanity_function
    def validate(self):
        return sn.all([
            sn.assert_found(r'RANKS=4', self.stdout),
            sn.assert_found(r'SUM_OK=1', self.stdout),
        ])
