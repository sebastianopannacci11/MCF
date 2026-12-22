import serie
import numpy as np
import time
from numba import jit

# Uso della funzione armonica
n = 1000000

t_inizialec = time.time()
s_n_c = serie.armonica(n)
t_finalec = time.time()

dt_c = t_finalec - t_inizialec

print(f"La serie armonica dei primi {n} numeri naturali è:", s_n_c)

def armonica(n=1000):
    s = 0.0
    for k in range(1, n + 1):
        s += 1.0 / k
    return s

# Uso della funzione armonica
n = 1000000

t_inizialepy = time.time()
s_n_py = armonica(n)
t_finalepy = time.time()

dt_py = t_finalepy - t_inizialepy

print(f"La serie armonica dei primi {n} numeri naturali è:", s_n_py)

# Confronto risultati e tempo impiegato
print('C   somma = {:.0f}   durata = {:.6f} s'.format( s_n_c,  dt_c ))
print('py  somma = {:.0f}   durata = {:.6f} s'.format( s_n_py, dt_py))

# Funzione con python ma utilizzando jit

@jit(nopython=True)
def armonica_new(n):
    s = 0.0
    for k in range(1, n + 1):
        s += 1.0 / k
    return s

t_inizialejit = time.time()
s_n_jit = armonica(n)
t_finalejit = time.time()

dt_jit = t_finalejit - t_inizialejit

# Confronto anche con jit
print('jit  somma = {:.0f}   durata = {:.6f} s'.format( s_n_jit,  dt_jit))

