# reframe/settings.py
site_configuration = {
    'systems': [{
        'name': 'cluster',
        'descr': 'Student HPC Cluster',
        'hostnames': [r'magny1'],
        'modules_system': 'nomod',
        'partitions': [
            {
                'name': 'login',
                'descr': 'Login node - local execution, no Slurm',
                'scheduler': 'local',
                'launcher': 'local',
                'environs': ['gnu'],
            },
            {
                'name': 'compute',
                'descr': 'Compute nodes',
                'scheduler': 'slurm',
                'launcher': 'mpirun',
                'access': ['--partition=compute'],
                'environs': ['gnu'],
                'max_jobs': 4,
            }
        ]
    }],
    'environments': [{
    	'name': 'gnu',
    	'cc': 'gcc',
    	'cxx': 'g++',
    	'ftn': 'gfortran',
    }],
    'logging': [{
        'handlers': [{'type': 'file', 'name': 'reframe.log', 'level': 'debug'}]
    }]
}
