import reframe as rfm
import reframe.utility.sanity as sn
from reframe.core.backends import getlauncher

@rfm.simple_test
class MpiTest(rfm.RegressionTest):
    descr = 'e4s mpi suite'
    valid_systems = ['magny1:compute']
    valid_prog_environs = ['gnu-mpi']
    build_system = 'Make'
    sourcesdir = 'src/e4s/mpich/'
    executable = './run.sh'

    # run.sh launches the MPI programs itself via mpiexec
    @run_before('run')
    def replace_launcher(self):
        self.job.launcher = getlauncher('local')()

    @sanity_function
    def validate(self):
        return sn.all([
            sn.assert_found(r'PASSED', self.stdout),
            sn.assert_not_found(r'FAILED', self.stdout),
            sn.assert_eq(sn.count(sn.findall(r'PASSED', self.stdout)), 4),
    ])

@rfm.simple_test
class MpiLatencyTest(rfm.RunOnlyRegressionTest):
    descr = 'MPI point-to-point latency (OSU)'
    valid_systems = ['magny1:compute']
    valid_prog_environs = ['gnu-mpi']
    executable = 'osu_latency'
    num_tasks = 2
    num_tasks_per_node = 1

    @sanity_function
    def validate(self):
        return sn.all([
            sn.assert_found(r'# OSU MPI Latency Test', self.stdout),
            sn.assert_found(r'^1\s+\d', self.stdout), # message size needs to be measured
        ])

    @performance_function('us')
    def latency(self):
        return sn.extractsingle(
            r'^1\s+(?P<lat>\S+)', self.stdout, 'lat', float
        )

    reference = {
        'magny1:compute': {
            'latency': (2.37, None, 0.20)  # 20 percent tolerance to measured value
        }
    }

@rfm.simple_test
class MpiBandwidthTest(rfm.RunOnlyRegressionTest):
    descr = 'MPI point-to-point bandwidth (OSU)'
    valid_systems = ['magny1:compute']
    valid_prog_environs = ['gnu-mpi']
    executable = 'osu_bw'
    num_tasks = 2
    num_tasks_per_node = 1

    @sanity_function
    def validate(self):
        return sn.all([
            sn.assert_found(r'# OSU MPI Bandwidth Test', self.stdout),
            sn.assert_found(r'^65536\s+\d', self.stdout), # message size needs to be measured
        ])

    @performance_function('MB/s')
    def bandwidth(self):
        # peak at 65536 bytes
        return sn.extractsingle(
            r'^65536\s+(?P<bw>\S+)', self.stdout, 'bw', float
        )

    reference = {
        'magny1:compute': {
            'bandwidth': (3575.44, -0.20, None, 'MB/s')
        }
    }
