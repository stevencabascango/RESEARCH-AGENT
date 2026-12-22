# Ensayo 005 · La semitraza incierta cambia las sondas óptimas

**22 de diciembre de 2026** · [Bitácora](../../Bitacora_de_investigacion.md) · [Cálculo](calculo.py) · [48 casos](datos.csv) · [Controles](../../pruebas/test_ensayo_005.py)

**Pregunta.** ¿Cuánto error admite la lectura de la semitraza antes de que el tetraedro supere a la bipirámide del [ensayo 004](../004/README.md)? El objetivo es una garantía uniforme de clasificación con cuatro intensidades y una quinta lectura auxiliar.

**Hallazgo.** Escribamos $d=\delta/\varepsilon$, donde $\delta$ acota el error de la semitraza y $\varepsilon>0$ el de cada intensidad. La bipirámide con tres sondas ecuatoriales espaciadas $120°$ pierde su ventaja frente al tetraedro en $d=0{,}112708994\ldots$. Con una ecuatorial invertida la pierde ya en $0{,}080919301\ldots$. La elección entre esas opciones era incompleta. Al dejar variar la altura común del trío aparece un óptimo que vence al tetraedro hasta $0{,}119786708\ldots$. Demuestro esta última comparación para toda la familia de latitudes comunes con $0\le d\le1/6$. Queda abierta la optimización sin simetría impuesta.

## 1. Un criterio necesario y suficiente para cinco lecturas

En la carta $L_A=\{[Av:v]\mid 0\ne v\in\mathbb C^2\}$ de rectas de $\mathbb{CP}^3$, $A,B$ son matrices complejas de orden dos. Igualar las segundas componentes de los representantes reduce la incidencia a $\ker(A-B)\ne0$. Para $G=(A-B)^\dagger(A-B)=cI+r\cdot\sigma$, con las matrices de Pauli, $\lambda_{\min}=c-\|r\|$. Cualquier $G\succeq0$ es realizable tomando $A=\sqrt G$, $B=0$. Las intensidades pierden la acción unitaria izquierda sobre $A-B$.

Como en el ensayo anterior se promete $c\ge\gamma>0$ en ambas clases. En la clase 0 el autovalor mínimo es cero y en la clase 1 es al menos $\gamma$. Ahora $c$ puede diferir entre dos explicaciones de las mismas observaciones. Para sondas unitarias fijas con vectores de Bloch $n_j\in S^2$, las lecturas son

$$
y_j=c+n_j\cdot r+e_j,\quad |e_j|\le\varepsilon,\qquad
\widehat c=c+\eta,\quad |\eta|\le\delta.
$$

No se suponen distribuciones ni cancelación de errores. Suponemos que las $n_j$ generan $\mathbb R^3$. Definamos

$$
K(d)=\max\left\{s+\|x\|:\ |s|\le d,\quad |n_j\cdot x-s|\le1\quad (1\le j\le4)\right\}.
$$

El conjunto es compacto. La simetría simultánea $(s,x)\mapsto(-s,-x)$ permite tomar $s\ge0$ al maximizar.

**Proposición.** La clasificación para todos los errores admisibles es posible si y solo si $\gamma>2\varepsilon K(d)$.

Si dos clases comparten lecturas, $s=(c_1-c_0)/(2\varepsilon)$ y $x=(r_0-r_1)/(2\varepsilon)$ cumplen las bandas. Por la desigualdad triangular,

$$
\gamma\le c_1-\|r_1\|=(c_1-c_0)+\|r_0\|-\|r_1\|\le 2\varepsilon(s+\|x\|).
$$

Recíprocamente, sea $(s,x)$ un máximo con $s\ge0$. Tomemos $u=x/\|x\|$ o cualquier unitario si $x=0$. Para $C\ge\max(\gamma,2\varepsilon\|x\|)$ escojamos

$$
(c_0,r_0)=(C,Cu),\qquad
(c_1,r_1)=(C+2\varepsilon s,(C-2\varepsilon\|x\|)u).
$$

El autovalor mínimo de $G_1$, vale $2\varepsilon K(d)$. Si alcanza o supera $\gamma$, el punto medio de las cinco lecturas ideales es admisible en ambas clases. Esto incluye la igualdad. Cuando hay garantía, basta decidir si las bandas observadas admiten algún $(c,r)$ con $c\ge\gamma+\|r\|$. En caso afirmativo las rectas son disjuntas y en caso contrario son incidentes, bajo la promesa.

## 2. Tres diseños fijos, todos los cocientes de error

Denotemos por $z$ la altura de $x$. Sea $e_j$ aquí una de las tres direcciones planas de azimut $0°,120°,240°$ y $p_j=e_j\cdot x_{\rm plano}$. Entonces $\sum p_j=0$ y $\|x_{\rm plano}\|^2=(2/3)\sum p_j^2$, por multiplicación directa. Toda terna de suma cero aparece, pues la aplicación tiene rango dos.

**B. Polo norte y trío ecuatorial.** La banda polar permite el máximo $|z|=1+s$. Las otras exigen $s-1\le p_j\le s+1$. Esto implica $s\le1$. Para maximizar la suma de cuadrados sobre la sección del cubo basta un vértice, donde dos coordenadas alcanzan límites. Hasta permutación, son $(s+1,s-1,-2s)$ para $s\le1/3$ y $(s-1,s-1,2-2s)$ después. Así el máximo horizontal cuadrado para desplazamiento $w$ es

$$
H(w)=\begin{cases}
4/3+4w^2 & |w|\le1/3,\\
4(1-|w|)^2 & 1/3\le |w|\le1.
\end{cases}
$$

Se extendió a $w<0$ por simetría. Con $u=\min(d,1)$,

$$
K_B=u+\sqrt{(1+u)^2+H(u)}.
$$

La función crece hasta la saturación. En el segundo tramo la derivada es $1+(5u-3)/\sqrt{5-6u+5u^2}$, positiva ya en $1/3$ y creciente por convexidad de la norma de un vector afín.

**I. Invertir una ecuatorial.** Ahora $a=p_1,b=p_2,a+b=-p_3$ están en $[s-1,s+1]$. En particular $s\le3$. La norma plana al cuadrado es $4(a^2+ab+b^2)/3$.

Sea $L=s-1$, $U=s+1$. Para $0\le s\le1$, los vértices, salvo intercambio, son $(L,0),(U,0),(L,U)$. El último da $1+3s^2\le U^2$ para el polinomio. Para $1\le s\le3$ quedan $(L,L),(L,2)$ y su intercambio, y domina $(L,2)$ por monotonía en el primer cuadrante. Así, con $u=\min(d,3)$,

$$
K_I=u+\sqrt{(1+u)^2+\tfrac43\begin{cases}
(1+u)^2 & u\le1,\\
u^2+3 & u\ge1.
\end{cases}}
$$

Ambas ramas son crecientes antes de saturar. Invertir dos ecuatoriales equivale a invertir una y rotar el plano media vuelta. El signo polar se absorbe por reflexión. Esto cubre las orientaciones del diseño del 004. Para todo $d>0$ resulta $K_I>K_B$, por comparación de las partes horizontales y sus dominios.

**T. Tetraedro regular.** Las proyecciones $q_j=n_j\cdot x$ cumplen $\sum q_j=0$, $\|x\|^2=(3/4)\sum q_j^2$ por la identidad de marco [1]. De nuevo toda cuaterna de suma cero aparece. Se requiere $s\le1$. Los vértices fijan tres coordenadas en los extremos. Hasta permutación son $(U,L,L,1-3s)$ para $s\le1/2$ y $(L,L,L,-3L)$ después. El objetivo es $s+\sqrt{3-6s+9s^2}$ en el primer tramo, convexo por ser suma de una función lineal y una norma de un vector afín, y $3-2s$ en el segundo. Por ello, poniendo $u=\min(d,1/2)$,

$$
K_T=\max\{\sqrt3,\ u+\sqrt{3-6u+9u^2}\}.
$$

**Cruces.** Un valor menor de $K$ es mejor. El tetraedro conserva $K_T=\sqrt3$ hasta $d=(3-\sqrt3)/4$ y nunca excede 2. Igualar a $\sqrt3$ en las primeras ramas da

$$
d_I=\frac{\sqrt3-\sqrt{7/3}}{1+\sqrt{7/3}},\qquad
4d_B^2+(2+2\sqrt3)d_B-2/3=0,\quad d_B>0.
$$

Cada diseño supera a T por debajo de su cruce y pierde por encima. Para descartar un segundo cruce, en $d=3/10$ ambos ya tienen $K>2$ y son no decrecientes. En los extremos $d=0$ y $d\ge3$ se recuperan respectivamente el control de traza exacta y el régimen sin información auxiliar para estos tres diseños.

## 3. Una tercera estrategia y su óptimo dentro de una familia

Mantengamos el polo norte y tomemos tres sondas $(\sqrt{1-h^2}\,e_j,h)$ con $-1<h<1$. Llamemos $K_h$ al valor de este diseño. Los extremos $h=\pm1$ pierden rango. B corresponde a $h=0$ y T a $h=-1/3$. Fijados $s,z$, el desplazamiento efectivo es $w=s-hz$. Para $|w|\le1$ el máximo de $\|x\|^2$ es

$$
F_h(s,z)=z^2+\frac{H(s-hz)}{1-h^2},\qquad |z-s|\le1.
$$

**Teorema dentro de la familia.** Para $0\le d\le1/6$, escribamos $A=(1+d)^2+d^2+1/3$, $B'=d(1+d)$ y

$$
h_*=\frac{2B'}{A+\sqrt{A^2-4(B')^2}},\qquad
M(d)=d+\sqrt{(1+d)^2+\frac{4(1/3+(d-h_*(1+d))^2)}{1-h_*^2}}.
$$

Entonces $\min_h K_h=\min\{M(d),\sqrt3\}$. Los candidatos que lo alcanzan son $h_*$ y $-1/3$, respectivamente.

**Prueba, alturas pequeñas.** Para $|h|\le1/7$, $0\le s\le d$, se tiene $|s-hz|\le1/6+(7/6)/7=1/3$. Por convexidad en $z$ basta comparar $s\pm1$. La diferencia $F_h(s,s+1)-F_h(s,s-1)=4s(1-3h)/(1+h)$ es no negativa. El primer valor crece con $s$, pues es cuadrático convexo con término lineal $2(1-3h)/(1+h)$. En consecuencia $K_h=d+\sqrt{F_h(d,1+d)}$.

Para $0\le h\le h_c=(d+1/3)/(1+d)$ la elección $s=d,z=1+d$ sigue siendo factible en la primera rama de $H$, por lo que da una cota inferior para $K_h$. La derivada en $h$ de esa expresión bajo la raíz tiene el signo de $Ah-B'(1+h^2)$. Para $d>0$ la raíz menor $h_*$ cae entre 0 y $d/(1+d)\le1/7$ por los signos en ambos extremos. El producto de las dos raíces es uno. Para $d=0$ se minimiza en cero. La cota se alcanza así en la franja probada. Además $M(d)$ es estrictamente creciente porque en esa franja cada $K_h$ crece al menos como el término aditivo $d$.

**Exclusión del resto.** Para $h\ge h_c$, tomemos $s=d,z=(d+1/3)/h$. Como $0<z\le1+d$ y $d<1$, cumple la banda polar y $w=-1/3$. Por Cauchy–Schwarz,

$$
F_h(d,z)=\frac{(d+1/3)^2}{h^2}+\frac{16}{9(1-h^2)}
\ge(d+5/3)^2.
$$

Así $K_h\ge 5/3+2d>K_B$ en el intervalo, como se verifica elevando al cuadrado.

Para $h=-u<0$, sea $t=(1/3-u)/(1+u)$. Si $|t|\le d$, usemos $s=t,z=1+t$, invirtiendo simultáneamente los signos si $t<0$. Antes de invertir, $w=1/3$ y

$$
F_{-u}(t,1+t)=\frac{3(1+t)^3}{1+3t}\ge3
$$

porque $1+3t>0$ y $(1+t)^3-(1+3t)=t^2(3+t)$. Si $t>d$, la elección $s=d,z=1+d$ da $d\le w<1/3$, luego $K_h\ge K_B$. Si $t<-d$, se tiene $u>(d+1/3)/(1-d)$ y podemos tomar $s=d,z=-(d+1/3)/u$. La cota de Cauchy–Schwarz anterior se aplica otra vez. Con $K_T=\sqrt3$ en todo el intervalo, esto completa la prueba.

**Punto de cambio.** La raíz de $M(d)=\sqrt3$ está entre $0{,}11978670$ y $0{,}11978671$ por evaluación numérica. Es única por monotonía. La ventaja del ajuste se puede certificar sin depender de esos decimales.

## 4. Refutación concreta y reproducción

Fijemos $\varepsilon=1$, $\delta=7/60$, $\gamma=173/50$. El criterio exige $K<173/100$. Para H elegimos la altura racional $1/12$, cercana al óptimo. Las fracciones se obtienen antes de redondear.

| Diseño | $K$ exacto en este caso | $2K$ aproximado | ¿Garantiza decidir? |
|---|---|---:|---|
| B | $7/60+\sqrt{1897/720}$ | 3,479699 | No |
| I | $7/60+\sqrt{31423/10800}$ | 3,644806 | No |
| T | $\sqrt3$ | 3,464102 | No |
| H | $7/60+\sqrt{444761/171600}$ | 3,453176 | Sí |

Así se refuta la regla de elegir siempre el mejor de B y T. H también pierde frente a B en $d=0$. Una altura constante no reproduce la mejora en todo el intervalo.

**Control independiente.** Con B, $d=7/60$, $2\varepsilon=1$, tomemos $z=1+d$, $a=d-1$, $b=-2d$, $x=(a,(2b+a)/\sqrt3,z)$ y $s=d$. En la construcción de la sección 1 con $\gamma=C=d+\|x\|$, la diferencia de intensidades ideales es $(1,-1,-3d,1)$ y la diferencia de semitrazas en valor absoluto es $d$. Las pruebas evalúan directamente los productos hermíticos en espinores complejos y verifican la colisión en el punto medio.

Desde la carpeta del proyecto, con Python 3 y biblioteca estándar,

```sh
python3 -B ensayos/005/calculo.py
python3 -B -m unittest discover -s pruebas -v
```

El programa intersecta cuatro de las cinco fronteras de banda con todos los signos, descarta intersecciones inviables y compara radicales por cuadrados con control del signo. Usa coordenadas $(s,z,a,b)$ donde $a,b$ son proyecciones horizontales ya escaladas por $\sqrt{1-h^2}$. La tercera es $-a-b$ antes de invertir. Cada vértice tiene cuatro restricciones activas independientes, incluso si $d=0$ contando la igualdad. El máximo de una función convexa en el politopo se alcanza en algún vértice. El CSV conserva un testigo exacto por fila. Las pruebas comparan las fórmulas y el cálculo independiente, además de verificar alturas adicionales. El barrido finito no prueba la afirmación continua.

## 5. Método, alcance y siguiente pregunta

El error común al centrar las intensidades tiene un solo grado de libertad. Sustituir cada error por $\varepsilon+\delta$ permite perturbaciones incompatibles. Por ejemplo, para T con $d=7/60$ esa relajación da $K=(1+d)\sqrt3$ frente al exacto $\sqrt3$. Conservar el desplazamiento común permitió construir colisiones realizables y diseñar la altura que las limita.

La prueba supone errores absolutos acotados, una métrica hermítica auxiliar y sondas fijas. La separación espectral depende de esa métrica. Se excluyen $0<\lambda_{\min}<\gamma$. No se establece optimalidad global para $d>0$, ni se deduce una extensión a geometría twistorial curva o al problema googly.

**Pregunta 006.** Para $d=7/60$, ¿es el diseño de altura $h_*$ un mínimo local entre todas las cuaternas, módulo rotaciones? Calcularé las variaciones de los vértices activos al separar alturas y azimuts. Si la primera variación se anula, contrastaré el término cuadrático con una perturbación asimétrica verificable.

**Fuentes y atribución.** La geometría tetraédrica proviene de [1]. La lectura del radio mediante vértices polares en el caso centrado está en [2]. El enfoque de recuperación con información inexacta de [3] usa errores en norma dos. Aquí se deriva el criterio de clasificación para bandas con cotas distintas y se analizan sus extremos. No se afirma prioridad bibliográfica.

1. J. Řeháček, B.-G. Englert y D. Kaszlikowski (2004), [Minimal qubit tomography](https://arxiv.org/pdf/quant-ph/0405084#page=2), ecs. (2.5)–(2.8).
2. A. Bondarenko, A. Prymak y D. Radchenko, [Spherical coverings and X-raying convex bodies of constant width](https://arxiv.org/pdf/2011.06398#page=4), lema 2.
3. S. Foucart y C. Liao, [Optimal Recovery from Inaccurate Data in Hilbert Spaces](https://arxiv.org/abs/2111.02601), secciones 1 y 2.
