# Quality Assurance using CI/CD for HPC Software Stacks with Spack and ReFrame

## Abstract

High-performance computing (HPC) centers provide their users software stacks
that change steadily, while each change may affect the stability and
performance of a system. Nevertheless, stacks are often either tested
insufficiently or tested using non-portable in-house scripts, which are hard to
maintain.

With this thesis, we address this problem by making quality assurance a
routine part of every change to a software stack, while keeping the effort low
after an initial setup. For that, we build a pipeline using GitLab CI/CD that
automatically runs regression tests on an HPC software stack whenever a change
is pushed to the repository. We target two different systems, namely a cluster
with a batch scheduler and a module system, and a single machine with neither
of them. On the latter, the pipeline also deploys a stack declared with Spack,
which aims to serve as a reproducible baseline. For regression testing, the
pipeline combines tests written with ReFrame, stand-alone tests of Spack
packages and a check that all available modules load successfully. With our
work, we also examine to what extent existing test suites can be reused.
Finally, we evaluate the pipeline as a means of quality assurance regarding its
pitfalls, portability and fault detection.

ReFrame's design goal of making tests portable by separating test logic from
system-specific settings could be confirmed on our two systems. After the
initial setup, adding a test essentially only requires writing a test class, as
its CI job is generated automatically. However, our case studies made clear
that reusing tests carries risk. Tests often rely on hidden assumptions about
their original environment and even an established suite can contain faults.
Fault injection revealed gaps in our own implementation, as a passed pipeline
does not yet prove that all intended tests ran and were able to fail. Also,
changes made directly on the systems currently remain untested until the next
push. However, most of these gaps we found can be closed with small changes.
Overall, the pipeline turns testing into an automated and largely portable
workflow, although tests can ultimately only confirm what they were designed to
check.

## Overview

The GitLab pipeline in `.gitlab-ci.yml` tests the software stacks of two
systems: magny1, a single machine, and ants, a Slurm cluster. ReFrame generates a child pipeline per cluster
from the tests in `reframe/tests/`, and `ci/generate_pipeline.py` adjusts
them before they run. The Spack environment for magny1 is defined in
`environments/magny1/spack.yaml` and rebuilt when it changes.
`module_sweep.sh` checks that every module on ants can be loaded.

The pipeline is written for these two clusters and won't run elsewhere
without changes to `reframe/settings.py` and `.gitlab-ci.yml`.

## Branches

The `fault/*` branches each inject one fault for the evaluation, and
`portability/reuse-matmul-ants` reuses a magny1 test on ants.

## License

MIT. The MPI tests in `reframe/tests/src/e4s/` are taken from the
[E4S testsuite](https://github.com/E4S-Project/testsuite) and are under
their own MIT license.
