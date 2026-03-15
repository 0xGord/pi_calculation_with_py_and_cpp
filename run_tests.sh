#!/bin/bash

N=(10000000 50000000 100000000)
P=(1 2 4 8 12)

echo "lang,type,n,p,time" > results.csv

for n in "${N[@]}"
do

for p in "${P[@]}"
do

# C++ MPI
t=$(./bin/pi_mpi $n | awk '{print $2}')
echo "cpp,mpi,$n,$p,$t" >> results.csv

# Python MPI
t=$(mpirun --oversubscribe -np $p python3 python/pi_mpi.py $n | awk '{print $2}')
echo "python,mpi,$n,$p,$t" >> results.csv

# OpenMP
export OMP_NUM_THREADS=$p
t=$(./bin/pi_omp $n | awk '{print $2}')
echo "cpp,omp,$n,$p,$t" >> results.csv

# Numba
export NUMBA_NUM_THREADS=$p
t=$(python3 python/pi_numba.py $n | awk '{print $2}')
echo "python,omp,$n,$p,$t" >> results.csv

done
done