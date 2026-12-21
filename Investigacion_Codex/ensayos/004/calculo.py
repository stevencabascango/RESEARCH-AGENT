"""Vértices exactos del polar de cuatro pares antipodales. Solo biblioteca estándar."""
import csv
import sys
from fractions import Fraction as F
from itertools import combinations, product
from math import sqrt

# x_i = sqrt(g_i) q_i. Cada fila a representa n_i = a_i / sqrt(g_i)
# por componentes, de modo que n.x = a.q y ||x||² = suma g_i q_i².
BASE = (1, 1, 1)
HEX = (1, F(1, 3), 1)
Z = (0, 0, 1)
ECUADOR = ((1, 0, 0), (F(-1, 2), F(1, 2), 0), (F(-1, 2), F(-1, 2), 0))
DISENOS = {
    "bipiramide": (HEX, (Z, *ECUADOR)),
    "tetraedro": ((3, 3, 3), ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1))),
    "polarizacion": (BASE, (Z, (0, 0, -1), (1, 0, 0), (0, 1, 0))),
    "polo_inclinado": (HEX, ((F(3, 5), 0, F(4, 5)), *ECUADOR)),
    "cono": (HEX, (Z, *((F(4, 5)*a, F(4, 5)*b, F(3, 5)) for a,b,_ in ECUADOR))),
}


def punto(a, b):
    return sum(x*y for x,y in zip(a,b))


def cruz(a, b):
    return tuple(a[i]*b[j]-a[j]*b[i] for i,j in ((1,2),(2,0),(0,1)))


def vertices(diseno):
    """En rango tres, intersectar ternas de planos y filtrar por las ocho caras."""
    g, filas = diseno
    if len(filas) != 4 or len(g) != 3 or min(g) <= 0:
        raise ValueError("Se esperan cuatro ejes y una métrica diagonal positiva")
    for a in filas:
        if len(a) != 3 or sum(F(t*t)/d for t,d in zip(a,g)) != 1:
            raise ValueError("Cada eje debe ser unitario")
    resultado = set()
    for a,b,c in combinations(filas,3):
        dual = (cruz(b,c), cruz(c,a), cruz(a,b))
        det = punto(a,dual[0])
        if not det:
            continue
        for signos in product((-1,1), repeat=3):
            q = tuple(F(punto(signos,col))/det for col in zip(*dual))
            if all(abs(punto(u,q)) <= 1 for u in filas):
                resultado.add(q)
    return sorted(resultado)


def radio2(g, q):
    return sum(d*t*t for d,t in zip(g,q))


def rho2(diseno):
    vs = vertices(diseno)
    if not vs:  # Rango menor que tres. Existe una dirección invisible.
        return F(0)
    return F(1)/max(radio2(diseno[0],q) for q in vs)


def tabla(salida):
    w = csv.writer(salida, lineterminator="\n")
    w.writerow(("diseno","vertices","q1_extremo","q2_extremo","q3_extremo","R2","rho2","rho","gamma_sobre_epsilon_umbral"))
    for nombre,diseno in DISENOS.items():
        vs = vertices(diseno)
        q = max(vs, key=lambda x: radio2(diseno[0],x))
        r2 = radio2(diseno[0],q)
        w.writerow((nombre,len(vs),*q,r2,1/r2,f"{sqrt(1/r2):.9f}",f"{2*sqrt(r2):.9f}"))


if __name__ == "__main__":
    tabla(sys.stdout)
