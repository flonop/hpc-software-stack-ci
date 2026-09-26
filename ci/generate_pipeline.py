#!/usr/bin/env python3
import os
import yaml

PERFORMANCE_DEPENDENCIES = {
    'MatmulPerformanceTest': ['MatmulCorrectnessTest'],
    'MpiLatencyTest': ['MpiTest'],
    'MpiBandwidthTest': ['MpiTest'],
    'OpenBLASPerformanceTest': ['OpenBLASCorrectnessTest'],
}


def junit_file_from_script(script):
    for cmd in script:
        for part in cmd.split():
            if part.startswith('--report-junit='):
                return part.split('=', 1)[1]
    return None


def patch_job(name, job, project_dir, before_script, needs=None, tags=None):
    job['script'] = [cmd.replace(project_dir, '${CI_PROJECT_DIR}') for cmd in job['script']]
    job['before_script'] = before_script
    if tags is not None:
        job['tags'] = tags
    if needs is not None:
        job['needs'] = needs
    junit_file = junit_file_from_script(job['script'])
    job['artifacts'] = {
        'paths': [junit_file or 'rfm-stage/**/*.xml'],
        'reports': {
            'junit': junit_file or 'rfm-stage/**/*.xml'
        },
        'when': 'always'
    }


def main():
    reframe_magny1 = os.environ['REFRAME_ENV_MAGNY1']
    reframe_ants = os.environ['REFRAME_ENV_ANTS']
    project_dir = os.environ['CI_PROJECT_DIR']

    with open('pipeline-magny1.yml') as f:
        data = yaml.safe_load(f)

    for name, job in data.items():
        if isinstance(job, dict) and 'script' in job:
            patch_job(
                name, job, project_dir,
                before_script=[f'export PATH={reframe_magny1}/bin:$PATH'],
                needs=PERFORMANCE_DEPENDENCIES.get(name),
            )

    with open('pipeline-ants.yml') as f:
        ants_data = yaml.safe_load(f) or {}

    for name, job in ants_data.items():
        if isinstance(job, dict) and 'script' in job:
            needs = PERFORMANCE_DEPENDENCIES.get(name)
            patch_job(
                name, job, project_dir,
                before_script=[
                    f'export PATH={reframe_ants}/bin:$PATH',
                    'source /opt/spack/main/env.sh',
                ],
                needs=[f'ants-{dep}' for dep in needs] if needs else None,
                tags=['ants-login-runner'],
            )
            data[f'ants-{name}'] = job

    with open('pipeline-magny1.yml', 'w') as f:
        yaml.dump(data, f)


if __name__ == '__main__':
    main()
