"""Comprobaciones independientes de la clasificación con semitraza incierta."""
import io
import runpy
import unittest
from fractions import Fraction as F
from math import sqrt
from pathlib import Path

RUTA = Path(__file__).resolve().parents[1] / "ensayos" / "005"
m = runpy.run_path(str(RUTA / "calculo.py"))


def k(d, h, giro=False):
    v, r = m["extremo"](d, h, giro)
    return v[0]+sqrt(r)


class Ensayo005(unittest.TestCase):
    def test_tres_formulas_por_tramos(self):
        for d in (*m["MUESTRA"], F(2,7), F(5,11), F(7,9), F(8,5), F(13,5)):
            u = min(d, F(1,2))
            t = max(sqrt(3), u+sqrt(3-6*u+9*u*u))
            u = min(d, 1)
            b = u+sqrt((1+u)**2+(4/3+4*u*u if 3*u <= 1 else 4*(1-u)**2))
            u = min(d, 3)
            i = u+sqrt((1+u)**2+4/3*((1+u)**2 if u <= 1 else u*u+3))
            for nombre, esperado in (("T", t), ("B", b), ("I", i)):
                self.assertAlmostEqual(k(d, *m["DISENOS"][nombre]), esperado)

    def test_latitudes_reservadas(self):
        for d in (F(1,37), F(7,60), F(3,25), F(1,6)):
            mejor = min(sqrt(3), m["umbral_franja"](d))
            for h in (F(-9,10), F(-5,11), F(-2,7), F(-1,10), F(0),
                      F(2,25), F(1,7), F(1,5), F(2,3), F(9,10)):
                valor = k(d, h)
                self.assertGreaterEqual(valor+1e-12, mejor)
                if abs(h) <= F(1,7):
                    self.assertAlmostEqual(valor, d+sqrt(
                        (1+d)**2+4*(1/3+(d-h*(1+d))**2)/(1-h*h)))

    def test_frontera_de_la_banda_polar(self):
        for d in (F(1,10), F(7,60), F(1,6)):
            hc = (d+F(1,3))/(1+d)
            for h in ((F(1,3)+hc)/2, hc, hc+F(1,30)):
                z = min(1+d, (d+F(1,3))/h)
                w = d-h*z
                self.assertLessEqual(abs(w), F(1,3))
                self.assertLessEqual(abs(z-d), 1)
                a, b = w+1, w-1
                self.assertIn((d,z,a,b), m["vertices"](d,h))
                self.assertGreater(k(d,h), m["umbral_franja"](d))

    def test_cruces_y_altura(self):
        for izq, der, formula in [
                (0.08091930, 0.08091931, lambda d: d+(1+d)*sqrt(7/3)),
                (0.11270899, 0.11270900, lambda d: d+sqrt(7/3+2*d+5*d*d)),
                (0.11978670, 0.11978671, m["umbral_franja"])]:
            self.assertLess(formula(izq), sqrt(3))
            self.assertGreater(formula(der), sqrt(3))
        self.assertEqual(m["altura"](0), 0)
        with self.assertRaises(ValueError):
            m["altura"](F(1,4))

    def test_margen_racional(self):
        d, limite = F(7,60), F(173,100)
        for nombre, gana in (("B",False), ("T",False), ("I",False), ("H",True)):
            v, r = m["extremo"](d, *m["DISENOS"][nombre])
            self.assertGreater(limite, v[0])
            self.assertEqual(r < (limite-v[0])**2, gana)
            if gana:
                self.assertEqual((v[0],r), (d,F(444761,171600)))

    def test_colision_hermitica_sin_enumeracion(self):
        # B, epsilon=1/2. Construcción directa de dos matrices y cinco lecturas.
        d = 7/60
        z, a, b = 1+d, d-1, -2*d
        y = (2*b+a)/sqrt(3)
        r = sqrt(a*a+y*y+z*z)
        gamma = d+r
        c0, c1 = gamma, gamma+d
        # G0=c0 I + c0 U, G1=c1 I + d U, U^2=I.
        self.assertAlmostEqual((z/r)**2+abs((a-1j*y)/r)**2, 1)
        self.assertAlmostEqual(c1-d, gamma)
        def intensidad(c, t, u, w):
            p, q, l = c+t*z/r, t*(a-1j*y)/r, c-t*z/r
            return (u.conjugate()*(p*u+q*w)+w.conjugate()*(q.conjugate()*u+l*w)).real
        raices = [1, (-1+1j*sqrt(3))/2, (-1-1j*sqrt(3))/2]
        sondas = [(1,0)]+[(1/sqrt(2),v/sqrt(2)) for v in raices]
        for (u,w), dif in zip(sondas, (1,-1,-3*d,1)):
            x0 = intensidad(c0,c0,u,w)
            x1 = intensidad(c1,d,u,w)
            self.assertAlmostEqual(x0-x1,dif)
            self.assertLessEqual(abs(x0-x1)/2, .5+1e-14)
        self.assertAlmostEqual((c1-c0)/2, d/2)

    def test_csv_y_empates(self):
        f = io.StringIO()
        m["tabla"](f)
        self.assertEqual(f.getvalue(), (RUTA/"datos.csv").read_text(encoding="utf-8"))
        self.assertFalse(m["mayor"](1,1,0,4))
        self.assertFalse(m["mayor"](0,4,1,1))
        with self.assertRaises(ValueError):
            m["vertices"](-1)
