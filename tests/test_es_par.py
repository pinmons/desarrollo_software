import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'funciones')))

from es_par import es_par
a=int(input())
b=int(input())
print(es_par(a))
print(es_par(b))