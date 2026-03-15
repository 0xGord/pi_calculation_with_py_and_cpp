from mpi4py import MPI
import sys
import time
import math

comm = MPI.COMM_WORLD
rank = comm.Get_rank()
size = comm.Get_size()

n = int(sys.argv[1])

h = 1.0 / n

local_n = n // size

start = rank * local_n
end = (rank+1) * local_n

sum_local = 0.0

t1 = time.time()

for i in range(start,end):
    x = h*(i+0.5)
    sum_local += 4.0/(1.0+x*x)

pi_local = h * sum_local

pi = comm.reduce(pi_local,op=MPI.SUM,root=0)

t2 = time.time()

if rank==0:
    print(pi,t2-t1)