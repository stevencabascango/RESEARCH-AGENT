"""Controles independientes de mediciones con errores absolutos acotados."""
import io
import runpy
import unittest
from fractions import Fraction as F
from math import sqrt
from pathlib import Path

CARPETA = Path(__file__).resolve().parents[1] / "ensayos" / "003"
m = runpy.run_path(str(CARPETA / "calculo.py"))
P, T, signos = m["POL"], m["TET"], m["CUBO"]


class Ensayo003(unittest.TestCase):
    def test_interpolacion_exacta_y_cotas(self):
        for d, par in ((P, (1, 8)), (T, (F(1, 2), F(9, 4)))):
            pares = set()
            for s in signos:
                c, *u = m["interpolar"](d, s)
                self.assertEqual(tuple(c + sum(a*b for a,b in zip(n,u)) for n in d[0]), s)
                c, r2 = m["componentes"](d, s)
                pares.add((abs(c), r2))
            self.assertIn(par, pares)
            self.assertEqual(pares, {(1,0), (0,3), par} | ({(1,4)} if d == P else set()))
        self.assertAlmostEqual(m["constante"](P), 1+2*sqrt(2))
        self.assertAlmostEqual(m["constante"](T), 2)

    def test_espinores_complejos_fuera_de_los_vertices(self):
        # Medir directamente los espinores en vez de usar la fila afín.
        for d in (P,T):
            y = []
            for n in d[0]:
                x,b,z = (t/sqrt(d[1]) for t in n)
                v = sqrt((1+z)/2)
                w = (x+1j*b)/(2*v) if v else 1
                # G = [[6, 1-2i], [1+2i, 4]].
                y.append((v*(6*v+(1-2j)*w) + w.conjugate()*((1+2j)*v+4*w)).real)
            c,r2 = m["componentes"](d,y)
            self.assertAlmostEqual(float(c),5)
            self.assertAlmostEqual(float(r2),6)

    def test_colision_exacta_en_el_umbral(self):
        # G0 = 6 P1 y G1 = 4 I. La primera fila da la dirección del proyector P1.
        y0 = [3+sum(a*b for a,b in zip(n,T[0][0])) for n in T[0]]
        self.assertEqual(y0, [6,2,2,2])
        y = [5,3,3,3]
        self.assertEqual([abs(a-b) for a,b in zip(y,y0)], [1]*4)
        self.assertEqual([abs(a-4) for a in y], [1]*4)
        with self.assertRaises(ValueError):
            m["decidir"](T,y,4,1)

    def test_caso_intermedio_con_ambiguedad_solo_en_polarizacion(self):
        # gamma = 5 y epsilon = 1. G0 = 3I + (9/5,12/5,0).sigma, G1 = 5I.
        self.assertEqual(F(9,5)**2+F(12,5)**2, 9)
        q0 = (3,3,F(24,5),F(27,5))
        y = tuple((a+5)/2 for a in q0)
        self.assertTrue(all(abs(a-5)<=1 and abs(a-b)<=1 for a,b in zip(y,q0)))
        with self.assertRaises(ValueError):
            m["decidir"](P,y,5,1)
        for s in signos:
            for q, clase in [((6,2,2,2),'incidentes'), ((5,5,5,5),'disjuntas')]:
                self.assertEqual(m["decidir"](T, [a+b for a,b in zip(q,s)],5,1), clase)

    def test_traza_conocida_y_caso_degenerado(self):
        for d in (P,T):
            self.assertEqual(max(m["componentes"](d,s)[1] for s in signos
                                 if m["componentes"](d,s)[0]==0), 3)
        with self.assertRaises(ValueError):
            m["constante"]((P[0][:3]+(P[0][0],),1))

    def test_datos_reproducibles(self):
        salida = io.StringIO()
        m["tabla"](salida)
        self.assertEqual(salida.getvalue(),(CARPETA/"vertices.csv").read_text(encoding="utf-8"))
