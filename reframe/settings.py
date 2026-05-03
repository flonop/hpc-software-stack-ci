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
                'scheduler': 'local',
                'launcher': 'mpirun',
                'access': ['--partition=compute'],
                'environs': ['gnu-mpi'],
                'max_jobs': 4,
            }
        ]
    }],
    'environments': [{
    	'name': 'gnu',
    	'cc': 'gcc',
    	'cxx': 'g++',
    	'ftn': 'gfortran',
    },
    {
        'name': 'gnu-mpi',
        'cc': 'mpicc',
        'cxx': 'mpicxx',
        'prepare_cmds': [
            'source /opt/spack/spack/share/spack/setup-env.sh',
            'spack load mpich@5.0.0',
            'spack load osu-micro-benchmarks',
        ],
    }],
    'logging': [{
        'handlers': [{'type': 'file', 'name': 'reframe.log', 'level': 'debug'}]
    }]
}
