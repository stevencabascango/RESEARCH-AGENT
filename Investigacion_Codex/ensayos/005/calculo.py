"""Incidencia con cinco lecturas. Enumeración racional independiente de las fórmulas."""
import csv
from fractions import Fraction as F
from itertools import combinations, product
from math import sqrt
import sys

DISENOS = {"B": (F(0), False), "I": (F(0), True),
           "T": (F(-1, 3), False), "H": (F(1, 12), False)}
MUESTRA = (0, F(1, 12), F(1, 9), F(7, 60), F(3, 25), F(1, 6),
           F(1, 3), F(1, 2), 1, 2, 3, 4)


def resolver(filas, rhs):
    m = [list(map(F, (*f, b))) for f, b in zip(filas, rhs)]
    for j in range(4):
        k = next((k for k in range(j, 4) if m[k][j]), None)
        if k is None:
            return None
        m[j], m[k] = m[k], m[j]
        m[j] = [t / m[j][j] for t in m[j]]
        for i in range(4):
            if i != j:
                m[i] = [a - m[i][j]*b for a, b in zip(m[i], m[j])]
    return tuple(f[-1] for f in m)


def vertices(d, h=0, invertir=False):
    """Coordenadas s, z, a, b. Las tres proyecciones planas suman cero."""
    d, h = F(d), F(h)
    if d < 0 or abs(h) >= 1:
        raise ValueError("Se requiere d >= 0 y |h| < 1")
    t = -1 if invertir else 1
    filas = [(1, 0, 0, 0), (-1, 1, 0, 0), (-1, h, 1, 0),
             (-1, h, 0, 1), (-1, t*h, -t, -t)]
    cotas = [d, 1, 1, 1, 1]
    vs = set()
    for ids in combinations(range(5), 4):
        for signos in product((-1, 1), repeat=4):
            v = resolver([filas[i] for i in ids],
                         [cotas[i]*u for i, u in zip(ids, signos)])
            if v is not None and v[0] >= 0 and all(
                    abs(sum(x*y for x, y in zip(f, v))) <= c
                    for f, c in zip(filas, cotas)):
                vs.add(v)
    return sorted(vs)


def norma2(v, h):
    _, z, a, b = v
    return z*z + F(4, 3)*(a*a+b*b+a*b)/(1-h*h)


def mayor(s, r, t, q):
    """Compara exactamente s+raíz(r) > t+raíz(q)."""
    if s < t:
        return not mayor_igual(t, q, s, r)
    u = s-t
    w = q-r-u*u
    return w < 0 or 4*u*u*r > w*w


def mayor_igual(s, r, t, q):
    # Solo se llama con s >= t.
    u = s-t
    w = q-r-u*u
    return w <= 0 or 4*u*u*r >= w*w


def extremo(d, h=0, invertir=False):
    vs = vertices(d, h, invertir)
    v = vs[0]
    for w in vs[1:]:
        if mayor(w[0], norma2(w, h), v[0], norma2(v, h)):
            v = w
    return v, norma2(v, h)


def altura(d):
    """Altura óptima en la franja del informe, con evaluación decimal."""
    if not 0 <= d <= F(1, 6):
        raise ValueError("Fuera del intervalo probado")
    a = (1+d)**2 + d*d + F(1, 3)
    b = d*(1+d)
    return 2*b/(a+sqrt(a*a-4*b*b))


def umbral_franja(d):
    h = altura(d)
    return d + sqrt((1+d)**2 + 4*(1/3 + (d-h*(1+d))**2)/(1-h*h))


def tabla(salida):
    w = csv.writer(salida, lineterminator="\n")
    w.writerow(("d", "diseno", "h", "s", "z", "a", "b", "norma2", "K", "gamma_sobre_epsilon"))
    for d in MUESTRA:
        for nombre, (h, giro) in DISENOS.items():
            v, r = extremo(d, h, giro)
            k = v[0] + sqrt(r)
            w.writerow((d, nombre, h, *v, r, f"{k:.10f}", f"{2*k:.10f}"))


if __name__ == "__main__":
    tabla(sys.stdout)
