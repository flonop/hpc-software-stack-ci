#include <stdio.h>
#include <mpi.h>

int main(int argc, char *argv[]) {
    MPI_Init(&argc, &argv);

    int rank, size;
    MPI_Comm_rank(MPI_COMM_WORLD, &rank);
    MPI_Comm_size(MPI_COMM_WORLD, &size);

    /* each rank contributes its rank number, sum = 0+1+2+...+(n-1) */
    int local = rank;
    int total = 0;
    MPI_Reduce(&local, &total, 1, MPI_INT, MPI_SUM, 0, MPI_COMM_WORLD);

    if (rank == 0) {
        int expected = (size * (size - 1)) / 2;
        printf("RANKS=%d\n", size);
        printf("SUM_OK=%d\n", total == expected);
    }

    MPI_Finalize();
    return 0;
}
