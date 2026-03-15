#include <iostream>
#include <omp.h>
#include <cmath>

double f(double x){
    return 4.0/(1.0+x*x);
}

int main(int argc,char** argv){

    long long n = atoll(argv[1]);

    double h = 1.0/(double)n;

    double sum = 0.0;

    double t1 = omp_get_wtime();

    #pragma omp parallel for reduction(+:sum)
    for(long long i=0;i<n;i++){
        double x = h*(i+0.5);
        sum += f(x);
    }

    double pi = h*sum;

    double t2 = omp_get_wtime();

    std::cout<<pi<<" "<<(t2-t1)<<std::endl;
}