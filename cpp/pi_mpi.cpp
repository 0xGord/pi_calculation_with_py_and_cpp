#include <mpi.h>
#include <iostream>
#include <cmath>

double f(double x) {
    return 4.0 / (1.0 + x*x);
}

int main(int argc, char** argv) {

    MPI_Init(&argc, &argv);

    int rank, size;

    MPI_Comm_rank(MPI_COMM_WORLD, &rank);
    MPI_Comm_size(MPI_COMM_WORLD, &size);

    long long n = atoll(argv[1]);

    double h = 1.0 / (double)n;

    long long local_n = n / size;
    long long start = rank * local_n;
    long long end = (rank + 1) * local_n;

    double sum = 0.0;

    double t1 = MPI_Wtime();

    for(long long i=start;i<end;i++){
        double x = h*(i+0.5);
        sum += f(x);
    }

    double local_pi = h*sum;
    double pi;

    MPI_Reduce(&local_pi,&pi,1,MPI_DOUBLE,MPI_SUM,0,MPI_COMM_WORLD);

    double t2 = MPI_Wtime();

    if(rank==0){
        std::cout<<pi<<" "<<(t2-t1)<<std::endl;
    }

    MPI_Finalize();
}