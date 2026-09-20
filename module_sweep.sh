#!/usr/bin/env bash
#
# module sweep test for tcl-based env modules
# for each moduel purge and load
# and record whether the load succeeded or failed.

PASS=0
FAIL=0

# specific to ants
source /opt/spack/main/env.sh

# discover and filter available modules
MODULES=$(module -t avail 2>&1 | grep -v ':$' | grep -v '^\s*$' | sed -E 's/\s*<L>\s*$//')

for mod in $MODULES; do
    module purge
    if module load "$mod" &>/dev/null; then
        echo "PASSED - $mod"
        PASS=$((PASS + 1))
    else
        echo "FAILED - $mod"
        FAIL=$((FAIL + 1))
    fi
done

echo "Total: $((PASS + FAIL))  Passed: $PASS  Failed: $FAIL"
