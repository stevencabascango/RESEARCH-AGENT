"""Ensayo 002. Matrices gaussianas pequeñas, sin umbrales numéricos."""
import itertools
import unittest
from collections import Counter

SONDAS = ((1, 0), (0, 1), (1, 1), (1, 1j))
DIRECCIONES = SONDAS + ((1, -1), (1, -1j))
ALFABETO = (0, 1, -1, 1j, -1j)


def intensidad(d, v):
    a, b, c, e = d
    x, y = v
    u, w = a*x + b*y, c*x + e*y
    return u.real**2 + u.imag**2 + w.real**2 + w.imag**2


def firma(d):
    return tuple(intensidad(d, v) for v in SONDAS)


def determinante_gram(q):
    a, b, s, t = q
    return a*b - ((s-a-b)**2 + (a+b-t)**2)/4


def control_exterior(d):
    """Expansión del determinante de los cuatro generadores en C^4."""
    a, b, c, e = d
    # Gráficas de A=D+B y B. Se evita usar la diferencia en el cálculo.
    f, g, h, k = (1+1j, 2, -1j, 1)
    m = ((a+f, b+g, f, g), (c+h, e+k, h, k),
         (1, 0, 1, 0), (0, 1, 0, 1))
    total = 0
    for p in itertools.permutations(range(4)):
        inv = sum(p[i] > p[j] for i in range(4) for j in range(i+1, 4))
        term = (-1)**inv
        for i, j in enumerate(p):
            term *= m[i][j]
        total += term
    return total


class Ensayo002(unittest.TestCase):
    def test_625_matrices_y_control_en_dimension_cuatro(self):
        conteo = Counter()
        for d in itertools.product(ALFABETO, repeat=4):
            a, b, c, e = d
            z = a*e - b*c
            self.assertEqual(control_exterior(d), z)
            q = firma(d)
            self.assertEqual(determinante_gram(q), z.real**2 + z.imag**2)
            tipo = 'iguales' if not any(d) else 'secantes' if z == 0 else 'disjuntas'
            conteo[tipo, 0 in q] += 1
        self.assertEqual(conteo, {('iguales', True): 1, ('secantes', True): 96,
                                  ('secantes', False): 48, ('disjuntas', False): 480})

    def test_seis_nucleos_y_optimo_binario(self):
        nucleos = Counter()
        for d in itertools.product(ALFABETO, repeat=4):
            aciertos = [v for v in DIRECCIONES if intensidad(d, v) == 0]
            if any(d) and aciertos:
                self.assertEqual(len(aciertos), 1)
                nucleos[aciertos[0]] += 1
        self.assertEqual(nucleos, {v: 24 for v in DIRECCIONES})
        for cuatro in itertools.combinations(DIRECCIONES, 4):
            self.assertEqual(sum(nucleos[v] for v in cuatro), 96)

    def test_direcciones_reales_insuficientes(self):
        regular, singular = (1, 0, 0, 1), (1, 1j, 0, 0)
        for v in itertools.product(range(-5, 6), repeat=2):
            self.assertEqual(intensidad(regular, v), intensidad(singular, v))
        self.assertEqual(firma(regular), (1, 1, 2, 2))
        self.assertEqual(firma(singular), (1, 1, 2, 0))

    def test_fuera_del_alfabeto(self):
        d = (2+3j, -1, 4+6j, -2)
        self.assertNotIn(0, firma(d))
        self.assertEqual(determinante_gram(firma(d)), 0)
        self.assertEqual(intensidad(d, (1, 2+3j)), 0)
        self.assertEqual(determinante_gram(firma((2+3j, -1, 4+6j, -1))), 13)

    def test_misma_intensidad_distinta_posicion_del_cruce(self):
        # En ambos pares D = diag(1,0). Se trasladan A y B por la identidad.
        for a, b, y in [((1,0,0,0), (0,0,0,0), 0), ((2,0,0,1), (1,0,0,1), 1)]:
            self.assertEqual(firma(tuple(x-z for x,z in zip(a,b))), (1,0,1,1))
            self.assertEqual((a[1],a[3]), (0,y))
            self.assertEqual((b[1],b[3]), (0,y))

    def test_ruido_con_error_acotado(self):
        eps = 1/1024
        for v in SONDAS:
            delta = intensidad((1,0,0,1/32),v) - intensidad((1,0,0,0),v)
            self.assertLessEqual(delta, eps*sum(abs(x)**2 for x in v))


if __name__ == '__main__':
    unittest.main()
