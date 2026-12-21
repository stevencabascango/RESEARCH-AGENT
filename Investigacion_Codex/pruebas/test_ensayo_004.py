"""Ensayo 004. Comprobaciones del cálculo polar y de una colisión en espinores."""
import cmath
import io
import runpy
import unittest
from fractions import Fraction as F
from itertools import combinations, product
from math import pi, sqrt
from pathlib import Path

RUTA = Path(__file__).resolve().parents[1] / "ensayos" / "004"
m = runpy.run_path(str(RUTA / "calculo.py"))
disenos, rho2 = m["DISENOS"], m["rho2"]


class Ensayo004(unittest.TestCase):
    def test_cinco_disenos(self):
        for nombre, r2, cantidad in [
            ("bipiramide", F(3,7), 12), ("tetraedro", F(1,3), 6),
            ("polarizacion", F(1,3), 8), ("polo_inclinado", F(3,16), 12),
            ("cono", F(81,250), 12)
        ]:
            with self.subTest(nombre=nombre):
                d = disenos[nombre]
                self.assertEqual(rho2(d), r2)
                self.assertEqual(len(m["vertices"](d)), cantidad)

    def test_colision_por_producto_hermitico(self):
        # G0=cI+x.sigma, G1=cI. Cálculo directo en C², sin usar el polar.
        c = sqrt(7/3)
        b = 1-1j/sqrt(3)
        self.assertAlmostEqual((c+1)*(c-1)-abs(b)**2, 0)
        espinores = [(1,0)] + [(1/sqrt(2), cmath.exp(2j*pi*k/3)/sqrt(2)) for k in range(3)]
        for (u,w), delta in zip(espinores, (1,1,0,-1)):
            y0 = u.conjugate()*((c+1)*u+b*w) + w.conjugate()*(b.conjugate()*u+(c-1)*w)
            y1 = c*(abs(u)**2+abs(w)**2)
            self.assertAlmostEqual(y0-y1, delta)
            y = c + delta/2
            self.assertLessEqual(max(abs(y-y0),abs(y-y1)), .5+1e-14)

    def test_extremos_y_signos(self):
        g, filas = disenos["bipiramide"]
        for s in product((-1,1), repeat=4):
            d = g, tuple(tuple(t*x for x in a) for a,t in zip(filas,s))
            self.assertEqual({m["radio2"](g,q) for q in m["vertices"](d)}, {F(7,3)})

    def test_rango_y_normalizacion(self):
        e = m["ECUADOR"]
        self.assertEqual(rho2((m["HEX"], (*e,e[0]))), 0)
        with self.assertRaises(ValueError):
            rho2((m["HEX"], (*e,(0,0,2))))

    def test_familia_racional(self):
        # Diez ejes unitarios, sin imponer simetría al elegir la cuaterna.
        a,b = F(3,5), F(4,5)
        ejes = [(1,0,0),(0,1,0),(0,0,1),(a,b,0),(a,-b,0),
                (0,a,b),(0,a,-b),(b,0,a),(b,0,-a),(F(1,3),F(2,3),F(2,3))]
        valores = [rho2((m["BASE"],d)) for d in combinations(ejes,4)]
        self.assertEqual(len(valores),210)
        self.assertEqual(min(valores),0)
        self.assertLess(max(valores), F(3,7))

    def test_datos(self):
        archivo = io.StringIO()
        m["tabla"](archivo)
        self.assertEqual(archivo.getvalue(), (RUTA/"datos.csv").read_text(encoding="utf-8"))
