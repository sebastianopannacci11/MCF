import numpy as np
import ctypes

# Si carica la libreria
_libserie = np.ctypeslib.load_library('libserie.so', 'modulo')

# Si stabiliscono i tipi di input/output
_libserie.armonica.argtypes = [ctypes.c_int]
_libserie.armonica.restype  = ctypes.c_double

def armonica(n):
    return _libserie.armonica(int(n))