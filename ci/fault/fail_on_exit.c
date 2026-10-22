#include <unistd.h>

__attribute__((destructor))
static void fail_on_exit(void)
{
    _exit(1);
}
