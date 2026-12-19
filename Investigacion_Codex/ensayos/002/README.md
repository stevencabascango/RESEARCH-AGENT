# Ensayo 002 · ¿Cuánta información decide la incidencia twistorial?

**19 de diciembre de 2026 · Resultado demostrado en un modelo de consultas exactas**

El ensayo 001 dejó una objeción. Una hipótesis podía sobrevivir a una batería completa de pruebas finitas porque otra coincidía en toda la muestra. Ahora las candidatas son dos clases de pares de rectas, incidentes y disjuntas. El criterio de éxito es distinguirlas para todo par admisible y demostrar el coste mínimo en cada modelo de observación. La comparación numérica mantiene fijas las direcciones, aunque cada intensidad contiene más información que un bit.

## 1. Control geométrico conocido

En la carta de gráficas de $\mathrm{Gr}(2,4)$, para $A,B\in M_2(\mathbb C)$, sean

$$
L_A=\{[Av:v]\mid v\in\mathbb C^2\setminus\{0\}\},\qquad D=A-B.
$$

La aplicación $[v]\mapsto[Av:v]$ identifica $\mathbb{CP}^1$ con una recta de $\mathbb{CP}^3$. Si $[Av:v]=[Bw:w]$, la igualdad proyectiva da $v=\lambda w$ y $Av=\lambda Bw=Bv$. El recíproco es inmediato. Así,

$$
L_A\cap L_B\simeq \mathbb P(\ker D),\qquad
L_A\cap L_B\ne\varnothing\iff\det D=0.
$$

Por convención $\mathbb P(0)=\varnothing$. Los rangos dos, uno y cero dan, respectivamente, rectas disjuntas, un punto y rectas coincidentes. Como control, el determinante de las cuatro columnas generadoras es

$$
\det\begin{pmatrix}A&B\\I&I\end{pmatrix}
=\det\begin{pmatrix}A-B&B\\0&I\end{pmatrix}
=\det D.
$$

En la correspondencia plana usual esto codifica la separación nula de puntos distintos del espacio-tiempo complejificado [1, 2]. Si las matrices se conocen, el determinante resuelve el problema directamente. Lo que sigue pregunta cuánto se puede inferir cuando **se ocultan las matrices**.

## 2. Consultas de sí o no

Cada consulta a $[v]\in\mathbb{CP}^1$ informa si $Dv=0$. Un algoritmo determinista que termine para $D=I$ visita un conjunto finito de direcciones en su trayectoria de respuestas negativas. Elíjase $[s:t]$ fuera de ese conjunto. La matriz

$$
D_*=\begin{pmatrix}t&-s\\0&0\end{pmatrix}
$$

tiene rango uno y núcleo generado por $(s,t)^\top$. Produce exactamente las mismas respuestas. Por inducción el algoritmo elige las mismas consultas, termina y falla en una de las dos entradas. El argumento cubre estrategias adaptativas y cualquier número finito de pasos en la trayectoria de la identidad. Una respuesta positiva sí certifica incidencia.

## 3. Cuatro intensidades exactas son necesarias y suficientes

Se fija una norma hermítica en el espacio de salida. Para cada representante especificado se obtiene el escalar real $q(v)=\|Dv\|^2$. Si se trabaja con direcciones sin escala, se mide $q(v)/\|v\|^2$ y se multiplica por la norma al cuadrado del representante conocido. No se presupone conocida la traza de $G=D^\dagger D$.

**Suficiencia.** Escribamos $G=\begin{pmatrix}a&z\\\bar z&b\end{pmatrix}$. Por polarización,

$$
a=q(e_1),\quad b=q(e_2),\quad
\Re z=\frac{q(e_1+e_2)-a-b}{2},\quad
\Im z=\frac{a+b-q(e_1+i e_2)}2.
$$

Así se calcula $\det G=ab-|z|^2=|\det D|^2$. Si el resultado es cero, $a+b=0$ distingue la coincidencia del cruce puntual, pues $G$ es semidefinida positiva. Además, $\ker G=\ker D$ por la identidad cuadrática.

**Necesidad, incluso con adaptación determinista.** Supóngase que el procedimiento termina con a lo sumo tres consultas en la entrada $D=I$. Sean $v_j$ las direcciones consultadas, con los representantes efectivamente usados. Las restricciones $v_j^\dagger H v_j=0$ son a lo sumo tres ecuaciones reales lineales sobre el espacio de matrices hermíticas de dimensión real cuatro. Existe una solución $H\ne0$. Cambiando su signo si hace falta, $\mu=\lambda_{\max}(H)>0$. Definamos

$$
G_*=I-H/\mu,\qquad D_*=\sqrt{G_*}.
$$

Los autovalores de $G_*$ son $1-\lambda_j(H)/\mu\ge0$ y al menos uno es cero. Por ello $D_*$ es singular y para toda consulta realizada $\|D_*v_j\|^2=\|v_j\|^2$. La misma trayectoria termina con la misma decisión para dos respuestas correctas incompatibles. Si se excluye la coincidencia, con al menos una consulta no nula $H$ no puede ser escalar y $D_*$ tiene rango uno. Sin consultas basta tomar cualquier matriz de rango uno.

**Criterio de diseño.** Para una lista fija, poder decidir la incidencia universalmente equivale a que los proyectores $v_jv_j^\dagger$ abarquen el espacio hermítico real completo. En efecto, la ortogonalidad para el producto $\operatorname{tr}(HK)$ produce precisamente el testigo anterior si falla la generación. Si lo abarcan, se recupera $G$ por linealidad. En dimensión $n$ el mismo argumento para matrices cuadradas da $n^2$ intensidades en el peor caso. Se alcanza con las $n$ direcciones de base y las dos combinaciones anteriores por cada par de índices.

La idea de mover un operador interior hasta la frontera sin alterar las observaciones tiene un antecedente en Carmeli y colaboradores [3]. Aquí se aplica al cono sin normalizar y a la trayectoria adaptativa sobre la identidad. No se reivindica prioridad. Si la traza positiva ya se conoce, bastan tres intensidades, pues $b$ se obtiene de $a$. Si se observa el vector $Dv$ completo, dos consultas de base recuperan $D$. El mínimo depende de la información permitida.

## 4. Intentos de refutación

**¿Bastan direcciones reales si se ensayan todas?** Considérense

$$
D_0=I,\qquad D_1=\begin{pmatrix}1&i\\0&0\end{pmatrix}.
$$

Para todo $x,y$ real, $|x+iy|^2=x^2+y^2$, de modo que todas las intensidades reales coinciden. Sobre $(1,i)$ se obtienen respectivamente 2 y 0. Este ejemplo descarta también la lectura de que cuatro direcciones arbitrarias sean suficientes.

**¿Se recupera el punto de cruce?** De las intensidades se conoce la dirección común en rango uno. Trasladar $(A,B)$ a $(A+C,B+C)$ conserva $D$ y cambia la primera componente del punto en $Cv$. Para $A=\operatorname{diag}(1,0)$, $B=0$, $C=I$, se pasa de $[0:0:0:1]$ a $[0:1:0:1]$. Sin una recta de referencia conocida, la posición queda indeterminada. La norma elegida es una estructura auxiliar. Este cálculo no reconstruye una métrica gravitacional ni resuelve el problema googly.

**¿Resiste al ruido?** En sondas unitarias, las intensidades para $\operatorname{diag}(1,0)$ y $\operatorname{diag}(1,\delta)$ difieren en $\delta^2|v_2|^2\le\delta^2$ para $\delta>0$ real. Con errores absolutos adversarios de tamaño máximo $\varepsilon>0$, si $\delta^2\le2\varepsilon$ el punto medio es una respuesta admisible común para cada dirección. Incluso observar todas las direcciones así no garantiza una decisión exacta sin hipótesis de separación.

## 5. Verificación independiente y resultado negativo

Se enumeran las $5^4=625$ matrices con entradas en $\{0,1,-1,i,-i\}$. Se fijan las cuatro sondas de la sección 3. El detector binario declara incidencia si encuentra algún cero. Se contrasta cada caso con el determinante de cuatro generadores por expansión en sus 24 permutaciones, usando una matriz $B$ fija distinta de cero.

| Geometría | Casos | Incidencias detectadas por ceros | Incidencias por polarización |
|---|---:|---:|---:|
| Rectas disjuntas | 480 | 0 | 0 |
| Intersección puntual | 144 | 96 | 144 |
| Coincidencia | 1 | 1 | 1 |

**Control combinatorio.** En rango uno, si una columna es cero hay 24 opciones no nulas para la otra en cada una de dos posiciones. Si ambas son no nulas, la segunda es un múltiplo de la primera por una de las cuatro unidades gaussianas. Cada una aporta otras 24 matrices. Hay seis direcciones posibles de núcleo con 24 casos por dirección. Cuatro consultas binarias cubren como máximo 96 cruces en este conjunto si se exige acertar también todas las disjuntas. Las elegidas alcanzan el máximo. La tasa de omisión de un tercio solo corresponde a este censo. En el continuo vale el argumento adversario de la sección 2.

**Control fuera del conjunto.** Para las filas $(2+3i,-1)$ y $(4+6i,-2)$, el núcleo contiene $(1,2+3i)$. Las cuatro consultas binarias fallan. Cambiar la última entrada a $-1$ elimina la incidencia y la polarización da $|\det D|^2=13$. El archivo de pruebas usa cantidades gaussianas pequeñas y fracciones diádicas representables exactamente.

[Pruebas reproducibles](../../pruebas/test_ensayo_002.py). Desde la raíz del proyecto ejecutar `python3 -B -m unittest discover -s pruebas -v`.

## 6. Decisión metodológica y próximo ensayo

Antes de ampliar la muestra, construir dos objetos que produzcan la misma transcripción y difieran en la propiedad buscada. Si existen, modificar la clase de observación y volver a buscar una pareja indistinguible. Aquí la fase relativa de una sonda resolvió una ambigüedad que sobrevivía a todas las direcciones reales.

**Pregunta 003.** Con cuatro sondas unitarias fijas y $|e_j|\le\varepsilon$, ¿qué separación mínima entre $\lambda_{\min}(G)=0$ y $\lambda_{\min}(G)\ge\gamma$ permite distinguir ambas clases en el peor caso? Comparar las sondas de polarización normalizadas con un tetraedro en la esfera de Bloch [4]. Evaluar los conjuntos de observaciones compatibles, pues minimizar el error medio de una reconstrucción no garantiza la mejor decisión frente a errores adversarios.

## Referencias y alcance

1. R. Penrose (1967), [Twistor Algebra](https://doi.org/10.1063/1.1705200). Marco twistorial original.
2. T. Adamo, [Lectures on twistor theory](https://arxiv.org/pdf/1712.02196#page=12), ecuación (1.28) y discusión contigua. Correspondencia plana de incidencia.
3. C. Carmeli, T. Heinosaari, J. Schultz y A. Toigo (2017), [Probing quantum state space](https://doi.org/10.1098/rspa.2016.0866), proposición 3.3 y sección 4.4. Problemas de pertenencia y rango para estados normalizados.
4. J. Řeháček, B.-G. Englert y D. Kaszlikowski (2004), [Minimal qubit tomography](https://doi.org/10.1103/PhysRevA.70.052321), sección II. Diseño tetraédrico para el siguiente ensayo.
