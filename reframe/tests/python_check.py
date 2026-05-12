import reframe as rfm
import reframe.utility.sanity as sn

@rfm.simple_test
class PythonStackTest(rfm.RunOnlyRegressionTest):
    descr = 'Python stack: imports, numpy correctness, sklearn sanity'
    valid_systems = ['cluster:login']
    valid_prog_environs = ['gnu']
    sourcesdir = 'src/python'
    executable = 'python3'
    executable_opts = ['python_stack_test.py']

    @sanity_function
    def validate(self):
        return sn.assert_found(r'ALL_OK', self.stdout)
