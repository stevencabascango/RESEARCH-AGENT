"""Ensayo 001. Identificación de reglas con matrices de entradas enteras.

Cada tupla (a, b, c, d) representa las filas (a, b) y (c, d).
Desde la raíz del proyecto, ejecutar python3 -B -m unittest discover -s pruebas -v.
"""

import unittest
from collections import Counter
from fractions import Fraction
from itertools import combinations, product


def reglas(matriz, pendiente=2):
    """Evalúa R1, R2, R3 y la extensión de R2 por la dirección (1, pendiente)."""
    a, b, c, d = matriz
    primera_nula = (a, c) == (0, 0)
    segunda_nula = (b, d) == (0, 0)
    extra = (a + pendiente * b, c + pendiente * d) == (0, 0)
    return (
        a * d - b * c == 0,
        primera_nula,
        primera_nula or segunda_nula,
        primera_nula or extra,
    )


class Ensayo001(unittest.TestCase):
    def test_identificacion_y_control_reservado(self):
        casos = [(1, 0, 0, 1), (0, 0, 0, 1), (1, 0, 0, 0)]
        candidatas = {1, 2, 3}
        for matriz, respuesta, restantes in zip(casos, [False, True, False], [3, 3, 1]):
            salida = reglas(matriz)
            candidatas = {i for i in candidatas if salida[i - 1] == respuesta}
            self.assertEqual(len(candidatas), restantes)
        self.assertEqual(candidatas, {2})
        self.assertFalse(reglas((1, -1, 0, 0))[1])

    def test_dos_consultas_distinguen_las_tres_reglas(self):
        primera = reglas((1, 0, 0, 0))[:3]
        segunda = reglas((1, -1, 0, 0))[:3]
        self.assertEqual(
            list(zip(primera, segunda)),
            [(True, True), (False, False), (True, False)],
        )

    def test_frecuencias_y_probabilidad_exacta(self):
        respuestas = [reglas(m)[:3] for m in product((-1, 0, 1), repeat=4)]
        self.assertEqual(len(respuestas), 81)
        self.assertEqual(Counter(respuestas), {
            (False, False, False): 48,
            (True, True, True): 9,
            (True, False, True): 8,
            (True, False, False): 16,
        })
        total = utiles = 0
        # Las parejas se forman por posición, incluso si comparten respuestas.
        for x, y in combinations(respuestas, 2):
            total += 1
            if len(set(zip(x, y))) == 3:
                utiles += 1
        self.assertEqual((utiles, total), (128, 3240))
        self.assertEqual(Fraction(utiles, total), Fraction(16, 405))

    def test_contraejemplo_al_ampliar_el_dominio(self):
        for m in product((-1, 0, 1), repeat=4):
            _, r2, _, r4 = reglas(m)
            self.assertEqual(r2, r4, m)
        self.assertEqual(reglas((2, -1, 0, 0)), (True, False, False, True))

    def test_extension_en_otros_dominios_finitos(self):
        # Si |a|, |b| <= n, entonces a + (n+1)b = 0 implica a = b = 0.
        for n in (2, 3, 4):
            with self.subTest(cota=n):
                k = n + 1
                for m in product(range(-n, n + 1), repeat=4):
                    _, r2, _, extension = reglas(m, k)
                    self.assertEqual(r2, extension, m)
                self.assertEqual(reglas((k, -1, 0, 0), k)[1::2], (False, True))


if __name__ == "__main__":
    unittest.main()
