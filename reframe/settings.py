site_configuration = {
    'systems': [{
        'name': 'magny1',
        'descr': 'magny1',
        'hostnames': [r'magny1'],
        'modules_system': 'nomod',
        'partitions': [
            {
                'name': 'login',
                'descr': 'login nodes',
                'scheduler': 'local',
                'launcher': 'local',
                'environs': ['gnu'],
            },
            {
                'name': 'compute',
                'descr': 'compute nodes',
                'scheduler': 'local',
                'launcher': 'mpirun',
                'access': ['--partition=compute'],
                'environs': ['gnu-mpi'],
                'max_jobs': 4,
            }
        ]
    },
    {
        'name': 'ants',
        'descr': 'ants',
        'hostnames': [r'ants'],
        # provided as a spack package
        # requires `source /opt/spack/main/env.sh` BEFORE reframe starts
        # so modulecmd is on PATH for ReFrame's module-system sanity check
        # env.sh only exists on ants!
        'modules_system': 'envmod',
        'partitions': [
            {
                'name': 'compute',
                'descr': 'compute nodes',
                'scheduler': 'slurm',
                'launcher': 'srun',
                # only identical EPYC 7443 nodes ant[13-20]
                'access': ['--exclude=ant6,ant10,ant11'],
                'prepare_cmds': ['source /opt/spack/main/env.sh || exit 1'],
                'environs': ['gnu-openblas'],
                'max_jobs': 4,
            }
        ]
    }],
    'environments': [{
        'name': 'gnu',
        'cc': 'gcc',
        'cxx': 'g++',
        'ftn': 'gfortran',
        'prepare_cmds': [
            # fault injection: build a library that ends every process with exit code 1
            'gcc -shared -fPIC -o libfailonexit.so "$CI_PROJECT_DIR/ci/fault/fail_on_exit.c" || exit 1',
            'source /opt/spack/spack/share/spack/setup-env.sh || exit 1',
            'spack env activate /opt/spack/envs/magny1 || exit 1',
            'spack load py-numpy@2.3.5 || exit 1',
            'spack load py-pandas@3.0.2 || exit 1',
            'spack load py-scikit-learn@1.8.0 || exit 1',
            'spack load py-matplotlib@3.10.8 || exit 1',
            # fault injection: load it into every following program
            'export LD_PRELOAD="$PWD/libfailonexit.so"',
        ],
    },
    {
        'name': 'gnu-mpi',
        'cc': 'mpicc',
        'cxx': 'mpicxx',
        'prepare_cmds': [
            'source /opt/spack/spack/share/spack/setup-env.sh || exit 1',
            'spack env activate /opt/spack/envs/magny1 || exit 1',
            'spack load mpich@5.0.0 || exit 1',
            'spack load osu-micro-benchmarks || exit 1',
        ],
    },
    {
        'name': 'gnu-openblas',
        'cc': 'gcc',
        'cxx': 'g++',
        'ftn': 'gfortran',
        'modules': [
            'openblas/0.3.29-jf6xgmk',
            'py-numpy/2.2.4-jolhhjs',
    ],
    }],
    'logging': [{
        'handlers': [{'type': 'file', 'name': 'reframe.log', 'level': 'debug'}]
    }]
}
