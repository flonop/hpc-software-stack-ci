@rfm.simple_test
class MpiHelloTest(rfm.RegressionTest):
    descr = 'MPI: all ranks launch and reduce correctly'
    valid_systems = ['cluster:compute']
    valid_prog_environs = ['gnu']
    num_tasks = 4
    build_system = 'SingleSource'
    sourcepath = 'mpi_test.c'

    prebuild_cmds = [
        'spack load mpich@5.0.0',
    ]
    prerun_cmds = [
        'spack load mpich@5.0.0',
    ]

    def __init__(self):
        self.build_system.cc = 'mpicc'

    @sanity_function
    def validate(self):
        return sn.all([
            sn.assert_found(r'RANKS=4', self.stdout),
            sn.assert_found(r'SUM_OK=1', self.stdout),
        ])
