"""Cálculo reproducible de los márgenes de incidencia. Solo biblioteca estándar."""
from fractions import Fraction as F
from itertools import product
from math import sqrt
import csv
import sys

# Se usa u = r / escala. Las filas n*escala son enteras.
POL = (((0, 0, 1), (0, 0, -1), (1, 0, 0), (0, 1, 0)), 1)
TET = (((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)), 3)
CUBO = tuple(product((-1, 1), repeat=4))


def interpolar(diseno, y):
    """Devuelve c y u para el sistema c + (n*escala).u = y en cuatro nodos."""
    filas, _ = diseno
    if len(filas) != 4 or len(y) != 4:
        raise ValueError("Se necesitan cuatro filas y cuatro observaciones")
    m = [list(map(F, (1, *n, yi))) for n, yi in zip(filas, y)]
    for i in range(4):
        k = next((j for j in range(i, 4) if m[j][i]), None)
        if k is None:
            raise ValueError("Sondas afínmente dependientes")
        m[k], m[i] = m[i], m[k]
        m[i] = [a / m[i][i] for a in m[i]]
        for j in range(4):
            if j != i:
                m[j] = [a - m[j][i]*b for a, b in zip(m[j], m[i])]
    return tuple(f[-1] for f in m)


def componentes(diseno, y):
    c, *u = interpolar(diseno, y)
    return c, diseno[1]*sum(x*x for x in u)


def constante(diseno):
    return max(abs(c)+sqrt(r2) for c, r2 in (componentes(diseno, s) for s in CUBO))


def decidir(diseno, y, gamma, epsilon):
    """Se presupone la promesa espectral. Rechaza un diseño sin garantía uniforme."""
    if gamma <= 0 or epsilon < 0:
        raise ValueError("Parámetros inadmisibles")
    c, r2 = componentes(diseno, y)
    # Se contrasta gamma > 2*epsilon*(|c_s| + sqrt(r2_s)) sin redondeos.
    for s in CUBO:
        cs, r2s = componentes(diseno, s)
        resto = F(gamma) - 2*F(epsilon)*abs(cs)
        if resto <= 0 or resto**2 <= 4*F(epsilon)**2*r2s:
            raise ValueError("No hay garantía uniforme para este umbral")
    resto = c - F(gamma)/2
    return "disjuntas" if resto > 0 and resto**2 > r2 else "incidentes"


def tabla(salida):
    w = csv.writer(salida, lineterminator="\n")
    w.writerow(["sondas", "s1", "s2", "s3", "s4", "c", "norma_r_cuadrado", "norma_operador_aprox"])
    for nombre, d in (("polarizacion", POL), ("tetraedro", TET)):
        for s in CUBO:
            c, r2 = componentes(d, s)
            w.writerow([nombre, *s, c, r2, format(abs(c)+sqrt(r2), ".12f")])


if __name__ == "__main__":
    tabla(sys.stdout)
