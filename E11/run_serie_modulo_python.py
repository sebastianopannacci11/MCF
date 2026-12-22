import numpy as np

def armonica(n=1000):
    s = 0.0
    for k in range(1, n + 1):
        s += 1.0 / k
    return s

# Uso della funzione armonica
n = 1000
s_n = armonica(n)

print(f"La serie armonica dei primi {n} numeri naturali è:", s_n)