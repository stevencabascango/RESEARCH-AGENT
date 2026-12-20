# Ensayo 003 · ¿Cuándo sobrevive la incidencia twistorial al ruido?

**20 de diciembre de 2026** · [Bitácora](../../Bitacora_de_investigacion.md) · [Cálculo](calculo.py) · [Datos de los 32 vértices](vertices.csv) · [Pruebas](../../pruebas/test_ensayo_003.py)

## Resultado y criterio de éxito

En el [ensayo 002](../002/README.md) se identificó una obstrucción a decidir la incidencia con ruido y sin separación previa. Este ensayo introduce una separación prometida y calcula el umbral exacto para garantizar cero errores de clasificación frente a **todo** error admisible. La comparación usa cuatro mediciones de intensidad en vectores unitarios fijos. El error absoluto de cada lectura es como máximo $\varepsilon$ y la traza se desconoce, salvo en el control de la sección 5.

| Posiciones en la esfera de Bloch | Condición necesaria y suficiente | Con error máximo 1 |
|---|---|---|
| Polarización del ensayo 002, normalizada | $\gamma>(2+4\sqrt 2)\varepsilon$ | $\gamma>7{,}656854\ldots$ |
| Tetraedro regular | $\gamma>4\varepsilon$ | $\gamma>4$ |

El tetraedro es óptimo entre **todas** las configuraciones fijas de cuatro sondas unitarias y único salvo simetrías y permutaciones de sus puntos de Bloch. La igualdad en cada umbral permite una observación ambigua. Con traza conocida la ventaja del tetraedro sobre este competidor desaparece.

## 1. De la pregunta geométrica a una prueba entre dos clases

Se mantienen las rectas $L_A=\{[Av:v]:v\ne0\}$ en $\mathbb{CP}^3$ con $A,B\in M_2(\mathbb C)$, $D=A-B$ y $G=D^\dagger D$. La incidencia equivale a $\ker D\ne0$ porque se necesita un mismo representante $v$ con $Av=Bv$. Para puntos distintos en la correspondencia plana esto codifica separación nula [1]. Elíjanse $\gamma>0$ y $\varepsilon\ge0$. Se promete exactamente una de las dos posibilidades

$$
\mathcal C_0=\{G\succeq0:\lambda_{\min}(G)=0\},\qquad
\mathcal C_1=\{G\succeq\gamma I\}.
$$

La primera admite coincidencia. La segunda exige $\sigma_{\min}(D)\ge\sqrt\gamma$. Las matrices con autovalor mínimo estrictamente entre cero y $\gamma$ quedan fuera de la garantía. Cualquier matriz positiva semidefinida se realiza con $A=\sqrt G$ y $B=0$, de modo que los contraejemplos de matrices dan rectas genuinas.

Escribimos $G=cI+r\cdot\sigma$, con las matrices de Pauli en el orden $x,y,z$ y $r\in\mathbb R^3$. Los autovalores son $c\pm\|r\|_2$. Para $v=(u,w)^\top$ unitario, su vector de Bloch es $n=(2\Re(\bar u w),2\Im(\bar u w),|u|^2-|w|^2)$. Se observa

$$
y_j=\underbrace{v_j^\dagger Gv_j}_{M(G)_j=c+n_j\cdot r}+e_j,\qquad |e_j|\le\varepsilon.
$$

No hay supuesto estadístico. La métrica hermítica utilizada para medir es auxiliar. La separación espectral depende de ella, aunque el hecho de que el núcleo sea no trivial es intrínseco a la incidencia.

## 2. Umbral exacto y decisión constructiva

Si los cuatro puntos son afínmente independientes, la matriz de filas $(1,n_j^\top)$ es invertible. Definimos

$$
K=\max_{\|s\|_\infty\le1}\|M^{-1}s\|_{\rm op}
=\max_{s\in\{-1,1\}^4}\bigl(|c_s|+\|r_s\|_2\bigr),
\qquad M^{-1}s=c_sI+r_s\cdot\sigma .
$$

La segunda igualdad sigue de la convexidad de la norma y de que el cubo es la envolvente convexa de sus vértices.

**Proposición.** La distancia mínima en norma supremo entre los conjuntos de lecturas ideales de ambas clases es exactamente $\gamma/K$. Se puede decidir siempre si y solo si $\gamma>2K\varepsilon$.

**Cota inferior.** Para $G_i\in\mathcal C_i$ y un vector unitario $x\in\ker G_0$,

$$
\gamma\le x^\dagger(G_1-G_0)x\le\|G_1-G_0\|_{\rm op}
\le K\|M(G_1)-M(G_0)\|_\infty .
$$

**Realización de la igualdad.** Tomamos un signo extremo $s$ y, cambiándolo por $-s$ si hace falta, hacemos que $H=M^{-1}s$ cumpla $\lambda_{\max}(H)=K$. Entonces

$$
G_1=\gamma I,\qquad G_0=\gamma(I-H/K).
$$

Todos los autovalores de $G_0$ son no negativos y uno es cero. La diferencia de lecturas es $(\gamma/K)s$. Si $\gamma\le2K\varepsilon$, el punto medio de las lecturas es compatible con ambos casos. Esto descarta cualquier regla de decisión infalible, incluso no lineal. Si $M$ es singular, se aplica la misma construcción a un $H\ne0$ del núcleo, reemplazando $K$ por su norma y ajustando el signo. Las lecturas coinciden aun sin ruido.

**Regla suficiente.** Con $M$ invertible, calcular $\widehat G=M^{-1}y$ sin proyectar al cono positivo. La fórmula de Rayleigh da $|\lambda_{\min}(\widehat G)-\lambda_{\min}(G)|\le K\varepsilon$. Si $\gamma>2K\varepsilon$, declarar disjuntas cuando $\lambda_{\min}(\widehat G)>\gamma/2$ e incidentes en caso contrario. La cota y el par extremo se complementan. La cota por sí sola no probaría optimalidad.

## 3. Dos diseños y una obstrucción universal

**Polarización.** Para $e_1,e_2,(e_1+e_2)/\sqrt2,(e_1+i e_2)/\sqrt2$ los nodos son $+z,-z,+x,+y$. Por tanto

$$
c_s=(s_1+s_2)/2,\quad r_s=(s_3-c_s,s_4-c_s,(s_1-s_2)/2).
$$

Si $s_1=-s_2$ el valor de la norma es $\sqrt3$. Si $s_1=s_2$ el máximo es $1+\sqrt8$, alcanzado por $(1,1,-1,-1)$.

**Tetraedro.** Se toman las cuatro ternas de signos de producto positivo divididas por $\sqrt3$. Se cumplen $\sum n_j=0$, $n_i\cdot n_j=-1/3$ para $i\ne j$ y $\sum n_j n_j^\top=4I/3$ [2]. En consecuencia

$$
c_s=\frac14\sum s_j,\qquad r_s=\frac34\sum s_j n_j.
$$

Con cero, uno o dos signos negativos se obtienen respectivamente $1,2,\sqrt3$ para la norma. Invertir todos los signos no la cambia. Así $K=2$. A separación fija, el límite de error tolerable aumenta por un factor $(1+2\sqrt2)/2\simeq1{,}9142$.

**Prueba directa de optimalidad global.** Para cuatro puntos afínmente independientes, sean $w_j$ las coordenadas baricéntricas del origen, posiblemente negativas. Suman uno y $\sum w_j n_j=0$. Elijamos $i$ con $w_i\le1/4$. Póngase $s_i=-1$ y los otros signos iguales a $+1$. Se tiene $c_s=\sum w_js_j=1-2w_i\ge1/2$ y $n_i\cdot r_s=-1-c_s$. Al ser $n_i$ unitario,

$$
K\ge c_s+\|r_s\|_2\ge1+2c_s\ge2.
$$

Si $K=2$, ningún peso puede ser menor que $1/4$, así que todos son iguales. Repitiendo para cada $i$, la igualdad de Cauchy–Schwarz obliga a $r_s=-3n_i/2$. Las otras ecuaciones dan $n_j\cdot n_i=-1/3$. Esto caracteriza al tetraedro regular.

**Contraste bibliográfico.** La norma de una función afín $c+r\cdot n$ sobre la bola unidad es $|c|+\|r\|_2$. Por tanto $K$ es la constante de Lebesgue de interpolación afín en la bola tridimensional. El resultado general de Nevskii [3, teorema 2] da también 2 en dimensión tres. El diseño tetraédrico y el mínimo de interpolación tienen precedentes. Este ensayo deriva explícitamente el paso a una decisión de incidencia con ruido adversario y ofrece una prueba tridimensional autocontenida, sin alegar prioridad.

## 4. Dos intentos de romper la garantía

**Justo en el umbral tetraédrico.** Para $\varepsilon=1$, $\gamma=4$ y $P_1=v_1v_1^\dagger$, tomar $G_0=6P_1$ y $G_1=4I$. Las lecturas ideales son $(6,2,2,2)$ y $(4,4,4,4)$. El dato $(5,3,3,3)$ está a distancia uno de ambas. La desigualdad estricta es indispensable.

**Caso intermedio reservado.** Para $\varepsilon=1$, $\gamma=5$, el tetraedro funciona para todo par prometido. En polarización considérese $G_0=3I+(9/5,12/5,0)\cdot\sigma$ y $G_1=5I$. El primero tiene autovalores 0 y 6. Sus lecturas son $(3,3,24/5,27/5)$, las del segundo son todas 5. El punto medio satisface las dos cotas de error. El fallo de la polarización es informativo, aun si se sustituye el algoritmo de reconstrucción.

## 5. Cambio de hipótesis que elimina la ventaja

Supongamos que se conoce exactamente $T=\operatorname{tr}G\ge2\gamma$. Ahora $c=T/2$ está fijado. Las diferencias se reducen a vectores $h$ con lecturas $n_j\cdot h$. En polarización los tres ejes dan $\max_j|n_j\cdot h|\ge\|h\|_2/\sqrt3$, con igualdad para $h=(1,1,1)/\sqrt3$. En el tetraedro la misma cota sale de la media de los cuatro cuadrados y se alcanza con $h=(1,0,0)$.

Los radios de Bloch son $c$ para la clase singular y a lo sumo $c-\gamma$ para la otra clase. Por desigualdad triangular sus vectores distan al menos $\gamma$. La distancia mínima entre lecturas es $\gamma/\sqrt3$ para **ambos diseños**, alcanzada tomando $r_0=ch$ y $r_1=(c-\gamma)h$ en la respectiva dirección unitaria de igualdad. La decisión uniforme es posible exactamente cuando $\gamma>2\sqrt3\,\varepsilon$. Basta comprobar si la caja de error alrededor del dato contiene alguna lectura de la clase singular. Si $T<2\gamma$, la segunda clase está vacía. La regla implementada en el código es la de traza desconocida.

## 6. Reproducción y decisión de investigación

Desde la carpeta del proyecto, con Python 3 y sin bibliotecas externas, ejecutar

```sh
python3 -B ensayos/003/calculo.py
python3 -B -m unittest discover -s pruebas -v
```

La primera orden emite los datos CSV. El cálculo de $c_s$ y $\|r_s\|^2$ usa fracciones exactas y la columna final muestra una aproximación decimal. La prueba independiente evalúa espinores complejos directamente. Otras pruebas cubren pérdida de rango del diseño, los dos pares anteriores y el archivo de datos. La parte universal proviene de las demostraciones. El resultado se limita a cuatro sondas fijas, direcciones calibradas y errores aditivos acotados. No establece optimalidad adaptativa, una métrica física ni una solución del problema googly.

**Cambio de método.** Comparar la distancia entre datos admisibles y construir una pareja que alcance la cota. Repetir la comparación al fijar un parámetro antes desconocido para aislar de dónde procedía la ventaja.

**Pregunta 004.** Con traza conocida, ¿qué cuatro ejes maximizan $\min_{\|h\|=1}\max_j|n_j\cdot h|$? Contrastar el tetraedro con un polo y tres ejes ecuatoriales separados por $60^\circ$. Al pasar al valor absoluto los nodos opuestos se identifican. Se buscará una cota global mediante el inradio de la envolvente convexa de los ocho puntos $\pm n_j$.

## Fuentes

1. T. Adamo, [Lectures on twistor theory](https://arxiv.org/pdf/1712.02196#page=12), ec. (1.28), para la correspondencia plana.
2. J. Řeháček, B.-G. Englert y D. Kaszlikowski, [Minimal qubit tomography](https://arxiv.org/pdf/quant-ph/0405084#page=2), 2004, ecs. (2.5)–(2.8), para la geometría tetraédrica. La función de pérdida aquí es diferente.
3. M. Nevskii, [The Minimum Norm of a Projector under Linear Interpolation on a Euclidean Ball](https://arxiv.org/abs/2305.00687), 2023, teorema 2 y corolario, para el óptimo de interpolación.
