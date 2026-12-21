# Ensayo 004 · Cuatro ejes óptimos para detectar incidencia con traza conocida

**21 de diciembre de 2026** · [Bitácora](../../Bitacora_de_investigacion.md) · [Código](calculo.py) · [Datos](datos.csv) · [Pruebas](../../pruebas/test_ensayo_004.py)

**Pregunta.** ¿Sigue siendo óptimo el tetraedro del [ensayo 003](../003/README.md) cuando se conoce exactamente la traza? El criterio de éxito es determinar el máximo global del error tolerable con cuatro sondas unitarias fijas, incluyendo configuraciones asimétricas y degeneradas.

**Resultado.** Conviene medir en un polo y tres direcciones ecuatoriales de azimuts $0°,120°,240°$. Al identificar direcciones opuestas se obtienen tres ejes ecuatoriales espaciados a $60°$. Los ocho puntos con ambos signos forman una bipirámide hexagonal regular en el ecuador, con polos a distancia uno del centro. En el modelo de abajo la garantía exacta es

$$
\boxed{\gamma>2\sqrt{7/3}\,\varepsilon}.
$$

Para una separación fija, el supremo del ruido permitido sube un $13{,}39\%$ respecto del tetraedro. La igualdad en el umbral ya admite confusión.

## 1. De las rectas a un problema de recubrimiento

En la carta de grafos de $\mathbb{CP}^3$, las rectas $L_A=\{[Av:v]\mid 0\ne v\in\mathbb C^2\}$ y $L_B$, para matrices complejas de orden dos, se cortan si y solo si $D=A-B$ tiene núcleo no trivial. En efecto, la segunda componente fija el mismo representante en ambos grafos. Sea $G=D^\dagger D=cI+r\cdot\sigma$, con matrices de Pauli y $r\in\mathbb R^3$. Sus autovalores son $c\pm\|r\|$. Se conoce $T=\operatorname{tr}G=2c\ge 2\gamma>0$. Las dos clases prometidas son

- incidencia, $\lambda_{\min}=0$, es decir $\|r\|=c$,
- separación, $\lambda_{\min}\ge\gamma$, es decir $\|r\|\le c-\gamma$.

Para el espinor unitario $v=(u,w)$ usamos $n=(2\Re(\bar u w),2\Im(\bar u w),|u|^2-|w|^2)$. Todo $n\in S^2$ aparece así, tomando $v=(\cos(\theta/2),e^{i\phi}\sin(\theta/2))$ en coordenadas esféricas. Se mide $\|Dv_j\|^2=c+n_j\cdot r$ con error aditivo arbitrario de módulo a lo sumo $\varepsilon$ en cada lectura. Conocido $c$, invertir un eje solo invierte el signo de su lectura centrada. Definamos

$$
\rho=\min_{\|h\|=1}\max_{1\le j\le 4}|n_j\cdot h|.
$$

La distancia mínima entre los datos ideales de las dos clases en norma infinito vale **exactamente** $\gamma\rho$. En efecto, $\|r_0-r_1\|\ge\gamma$ por desigualdad triangular inversa, y un minimizador $h$ permite tomar $r_0=ch$ y $r_1=(c-\gamma)h$. Ambas matrices se realizan mediante $A=\sqrt G$, $B=0$. Si $\gamma\rho\le 2\varepsilon$, el punto medio de los datos admite ambas respuestas. Si es mayor, basta comprobar si existe $\|r\|\le c-\gamma$ compatible con las cuatro bandas de error. Si existe, las rectas son disjuntas. En caso contrario, bajo la promesa, son incidentes.

El coseno del radio angular de recubrimiento de $\{\pm n_j\}$ es $\rho$. Equivale al inradio centrado de su envolvente convexa, pues su función de soporte en $h$ es $\max_j |n_j\cdot h|$. Si los ejes no generan $\mathbb R^3$, entonces $\rho=0$. En rango tres, sea

$$
P=\{x\in\mathbb R^3:\ |n_j\cdot x|\le1\ \forall j\},\qquad R=\max_{x\in P}\|x\|.
$$

En cada rayo $h$, el extremo se alcanza a distancia $1/\max_j |n_j\cdot h|$. Por tanto $R=1/\rho$, la descripción polar de [2, lema 2].

## 2. Cota universal y caracterización de la igualdad

**Proposición.** Para cuatro vectores unitarios en $\mathbb R^3$, $\rho\le\sqrt{3/7}$. La igualdad caracteriza la configuración de polo y hexágono anterior, salvo transformaciones ortogonales, signos y permutaciones.

**Realización.** Para ese diseño, si $h$ tiene altura $z$, la proyección horizontal forma a lo sumo $30°$ con algún vértice del hexágono, cuando es no nula. El máximo de las proyecciones absolutas es al menos

$$
\max\{|z|,(\sqrt3/2)\sqrt{1-z^2}\}\ge\sqrt{3/7}.
$$

Se alcanza con $z=\sqrt{3/7}$ y azimut $30°$. Falta excluir todos los diseños mejores.

**Reducción.** Supongamos rango tres. Por cambios de signos y permutación escribimos la única dependencia, salvo escala, como $\sum_i a_i n_i=0$ con $a_1\ge a_2\ge a_3\ge a_4\ge0$ y $a_1>0$. Omitir una columna con coeficiente no nulo deja una base, pues cualquier dependencia de las restantes sería independiente de la anterior.

### Caso A · $a_1+a_4\ge a_2+a_3$

Sea $N=[n_2\ n_3\ n_4]$. Denotemos por $J$ la matriz de unos de orden tres. Resolvemos $N^\top X=J-2I$. Cada columna $x$ de $X$ da dos productos $+1$ y uno $-1$. De la dependencia se obtiene

$$
a_1|n_1\cdot x|\le a_2+a_3-a_4\le a_1.
$$

En efecto, la mayor magnitud de las tres sumas con un signo menos se obtiene restando el menor coeficiente. Así las tres columnas pertenecen a $P$. La matriz $Q=2J/3-I$ es ortogonal porque $J^2=3J$. Por Cauchy–Schwarz para el producto de Frobenius,

$$
5=\operatorname{tr}(Q^\top(J-2I))
=\langle NQ,X\rangle_F
\le \sqrt3\,\|X\|_F\le 3R.
$$

Resulta $R^2\ge25/9>7/3$. Esto cubre incluso el empate entre las sumas iniciales.

### Caso B · $a_1+a_4<a_2+a_3$

En este caso $a_3>0$. Estudiamos la sección $x=n_4+u$, $u\perp n_4$. **Ambos lados de cada una de las otras tres bandas se alcanzan en la sección factible.** Para índices distintos $i,j,k$ de $\{1,2,3\}$, resolvemos $n_4\cdot x=1$, $n_i\cdot x=1$, $n_j\cdot x=-1$. Existe solución única porque $a_k>0$. Además,

$$
a_k|n_k\cdot x|\le |a_i-a_j|+a_4<a_k,
$$

pues $\max(a_i,a_j)+a_4<\min(a_i,a_j)+a_k$ por la hipótesis ordenada. Intercambiar $i,j$ da los signos opuestos. El argumento incluye $a_4=0$.

Supongamos $R^2\le7/3$, pues en otro caso ya terminamos. La sección factible está en el disco $\|u\|\le b=2/\sqrt3$. Para $i\le3$ escribimos $n_i=d_i n_4+\sqrt{1-d_i^2}\,w_i$, con $w_i$ unitario tangencial. La independencia anterior excluye $|d_i|=1$. La banda impone

$$
-1/t_i\le w_i\cdot u\le t_i,\qquad
t_i=\sqrt{(1-d_i)/(1+d_i)}.
$$

Como ambos lados se alcanzan, $t_i$ y $1/t_i$ son a lo sumo $b$. En el círculo $\|u\|=b$ los seis arcos cerrados donde se alcanza o sobrepasa algún límite cubren el círculo. De quedar un punto con las seis desigualdades estrictas, se podría aumentar ligeramente su radio y seguir en la sección, contradicción.

Los dos arcos de la banda $i$ tienen longitud angular total $2[f(\log t_i)+f(-\log t_i)]$, con $f(s)=\arccos(e^s/b)$. Esta función es estrictamente cóncava en el intervalo relevante, por continuidad en los extremos y porque en el interior

$$
f''(s)=-\frac{e^s/b}{(1-e^{2s}/b^2)^{3/2}}<0.
$$

Cada par aporta como máximo $4f(0)=2\pi/3$. Cubrir $2\pi$ con tres pares exige igualdad en todos y ausencia de solapamientos interiores. Luego $t_i=1$, los tres $d_i$ son cero y los seis arcos de anchura $\pi/3$ tienen centros equiespaciados. Obtenemos justamente el diseño de la realización, cuyo $R^2$ es $7/3$. Esto excluye toda mejora y prueba la unicidad indicada. $\square$

## 3. Intentos de refutación y medidas reproducibles

| Cuatro sondas de Bloch | $\rho^2$ | Se exige $\gamma/\varepsilon$ mayor que, si $\varepsilon>0$ |
|---|---:|---:|
| Polo y tres ecuatoriales | $3/7$ | 3,055050 |
| Tetraedro regular [3] | $1/3$ | 3,464102 |
| Polarización normalizada del 003 | $1/3$ | 3,464102 |
| Sustituir el polo por $(3/5,0,4/5)$ | $3/16$ | 4,618802 |
| Polo y tres puntos a altura $3/5$ con azimuts separados $120°$ | $81/250$ | 3,513642 |

Los decimales son orientativos. El umbral estricto es $2/\rho$. El tetraedro con sus antípodas forma un cubo, por lo que el máximo absoluto para $h$ es $\|h\|_1/\sqrt3$, de mínimo $1/\sqrt3$. Para la polarización solo quedan tres ejes cartesianos distintos y el mínimo de $\|h\|_\infty$ también es $1/\sqrt3$. El cociente de los supremos de ruido admisible, a $\gamma$ fijo, es $3/\sqrt7$. Para $\varepsilon=1$, $\gamma=16/5$ y $T=8$, solo el primer diseño de la tabla garantiza decidir.

**Colisión independiente en el límite.** Tomemos $c=\gamma=\sqrt{7/3}$, $\varepsilon=1/2$ y

$$
G_0=\begin{pmatrix}c+1&1-i/\sqrt3\\1+i/\sqrt3&c-1\end{pmatrix},
\qquad G_1=cI.
$$

Ambas tienen traza $2c$. La primera tiene determinante cero y traza positiva. Midiendo en $(1,0)$ y $(1,e^{2\pi i k/3})/\sqrt2$, $k=0,1,2$, la diferencia de intensidades es $(1,1,0,-1)$. Por eso $(c+1/2,c+1/2,c,c-1/2)$ es compatible con las dos clases.

**Cálculo.** Desde la carpeta del proyecto se ejecutan

```sh
python3 -B ensayos/004/calculo.py
python3 -B -m unittest discover -s pruebas -v
```

El programa intersecta ternas independientes de planos con todos los signos y descarta puntos que violan una banda. En rango tres todo vértice tiene alguna terna así y la norma alcanza su máximo en un vértice por convexidad. Las coordenadas del CSV usan $x_i=\sqrt{g_i}q_i$, con $g=(3,3,3)$ para el tetraedro, $(1,1,1)$ para polarización y $(1,1/3,1)$ en los otros tres casos. Así se calculan vértices y radios cuadrados con fracciones exactas. El CSV da un testigo extremo por diseño. Las pruebas incluyen las 16 orientaciones del óptimo y una búsqueda entre las $\binom{10}{4}=210$ cuaternas de diez ejes racionales. Ninguna superó la cota. La universalidad depende de la prueba de la sección 2.

## 4. Qué cambió y qué queda abierto

**Antecedentes.** Fowler, Tarnai y Gáspár [1] ya propusieron esta bipirámide como conjetura para cuatro pares antipodales, con radio angular $49{,}1066°$, consistente con $\arccos\sqrt{3/7}$. El paso al polar está documentado en [2]. La demostración de la sección 2 es la derivación de este ensayo. No se ha establecido prioridad bibliográfica ni se afirma resolver los casos con cinco o siete pares o el recubrimiento parcial de [1].

**Corrección al método.** La simetría tetraédrica era útil al interpolar un término constante desconocido. Fijarlo cambia las equivalencias entre mediciones. Primero hay que identificar esas equivalencias, después construir un par indistinguible y solo entonces optimizar el diseño. La relación entre cuatro vectores en dimensión tres permitió agotar los casos sin suponer simetría. Inclinar el polo y desplazar el ecuador empeoraron el resultado.

**Límites.** La métrica hermítica auxiliar fija los errores y el umbral espectral. La incidencia es geométrica, pero el margen numérico depende de esa métrica. $G$ pierde la acción unitaria izquierda sobre $D$ y el dato de incidencia por sí solo no localiza el cruce. Se excluyen las entradas con $0<\lambda_{\min}<\gamma$. No se deduce optimalidad con sondas adaptativas, traza incierta ni una solución del problema googly.

**Pregunta 005.** Si una lectura adicional $\hat c$ de la semitraza tiene error $\le\delta$, ¿para qué cocientes $\delta/\varepsilon$ sigue ganando la bipirámide al tetraedro? Compararé las orientaciones de los tres ejes ecuatoriales, pues invertir uno puede dejar de ser inocuo. Buscaré primero pares de clases opuestas que compartan las cinco lecturas y luego una cota coincidente, permitiendo $c\ge\gamma$ variable.

## Referencias primarias

1. P. W. Fowler, T. Tarnai y Zs. Gáspár (2002), [From circle packing to covering on a sphere with antipodal constraints](https://doi.org/10.1098/rspa.2002.0990), *Proc. R. Soc. Lond. A* **458**, 2275–2287, sección 3(b) y tabla 2.
2. A. Bondarenko, A. Prymak y D. Radchenko, [Spherical coverings and X-raying convex bodies of constant width](https://arxiv.org/pdf/2011.06398#page=4), lema 2.
3. J. Řeháček, B.-G. Englert y D. Kaszlikowski (2004), [Minimal qubit tomography](https://arxiv.org/pdf/quant-ph/0405084#page=2), ecs. (2.5)–(2.8). Se toma la configuración geométrica. El criterio de error usado aquí es distinto.
