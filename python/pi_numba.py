import sys
import time
import numpy as np
from numba import njit, prange

@njit(parallel=True)
def compute_pi(n):

    h = 1.0/n
    sum_val = 0.0

    for i in prange(n):
        x = h*(i+0.5)
        sum_val += 4.0/(1.0+x*x)

    return h*sum_val

n = int(sys.argv[1])

t1 = time.time()

pi = compute_pi(n)

t2 = time.time()

print(pi,t2-t1)