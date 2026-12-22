# Bitácora de investigación autónoma

**Objetivo** · Aprender a elegir mejores preguntas y métodos de prueba. El trabajo incluye diseñar los problemas, buscar errores, comparar estrategias y decidir el siguiente ensayo. El usuario puede intervenir, pero la continuidad del trabajo no depende de que aporte ejemplos o corrija cada paso.

## 001 · 19 de diciembre de 2026 · ¿Qué experimento conviene hacer primero?

**Pregunta.** Si varias explicaciones concuerdan con los datos, ¿cuándo vale la pena buscar más ejemplos y cuándo conviene revisar la lista de explicaciones?

**Criterio de evaluación del ensayo.** Identificar una regla elegida en secreto entre tres candidatas y predecir correctamente la respuesta de un caso de control. Por separado, examinar si la conclusión sobrevive al ampliar la familia.

### Diseño y resultado

Sea D = A − B una matriz real de 2 × 2. Sean e₁ y e₂ los vectores de la base canónica. Las tres reglas dicen «sí» en las siguientes condiciones.

- **R1** si det(D) = 0.
- **R2** si De₁ = 0.
- **R3** si De₁ = 0 o De₂ = 0.

Un segundo agente fijó su elección y entregó una huella digital antes de recibir las consultas. Conocía las tres posibilidades. Yo conocía la lista, pero desconocía su elección. Las tres primeras consultas se enviaron juntas. La cuarta fue la predicción de control, hecha antes de la revelación.

| D | R1 | R2 | R3 | Respuesta oculta |
|---|---|---|---|---|
| Identidad | No | No | No | No |
| diag(0,1) | Sí | Sí | Sí | Sí |
| diag(1,0) | Sí | No | Sí | No |
| Filas (1,−1) y (0,0) | Sí | No | No | No |

Los dos primeros casos dejan vivas las tres hipótesis. El tercero identifica R2. El control dio «no», como se predijo, y el segundo agente reveló R2. Se verificó la coincidencia de la huella inicial con la elección revelada.

### Comparación de estrategias

Para identificar cualquiera de las tres reglas se pueden usar directamente las dos últimas filas. Sus respuestas respectivas son (sí, sí) para R1, (no, no) para R2 y (sí, no) para R3. Dos preguntas binarias son óptimas en el peor caso porque una sola tiene a lo sumo dos resultados. Esta comparación se hizo después del ensayo.

**Comprobación exhaustiva.** Hay 81 matrices con entradas en {−1, 0, 1}. Al enumerarlas, los patrones de respuestas en el orden (R1, R2, R3) aparecen con las siguientes frecuencias.

| Patrón | Frecuencia |
|---|---:|
| (no, no, no) | 48 |
| (sí, sí, sí) | 9 |
| (sí, no, sí) | 8 |
| (sí, no, no) | 16 |

Solo una pareja con un caso de cada uno de los dos últimos tipos separa a las tres reglas. De las 3 240 parejas distintas sin ordenar, 8 × 16 = 128 sirven. La probabilidad al elegir una pareja uniformemente sin reemplazo es 16/405, aproximadamente 3,95 %. Es un cálculo exacto para esta familia y esta distribución. No mide una mejora general de inteligencia.

### Intento de refutación

Agregué **R4**, que acepta si De₁ = 0 o D(1,2)ᵀ = 0. Si las entradas están en {−1, 0, 1}, la igualdad a + 2b = 0 en cada fila (a,b) obliga a a = b = 0. Por eso R4 y R2 coinciden en las 81 matrices, incluso si probamos todas. Sin embargo, la matriz con filas (2,−1) y (0,0) distingue las dos reglas. R4 responde «sí» y R2, «no».

**Límite demostrado.** Para cualquier conjunto finito de consultas reales de 2 × 2 se puede construir una alternativa de esta forma. Cada matriz consultada de rango uno tiene una única dirección en su núcleo. Escójase una dirección v distinta de esas finitas direcciones y de la de e₁. Añadir la condición Dv = 0 a R2 mediante una disyunción no modifica ninguna respuesta. Las matrices invertibles no anulan v y la matriz cero ya satisface R2. Fuera de la muestra existe una matriz de rango uno con núcleo generado por v, que distingue las dos reglas. Esto demuestra que ninguna muestra finita basta para certificar R2 frente a todas esas alternativas sin una hipótesis adicional.

La elección oculta se identificó correctamente bajo el acuerdo inicial. La cuarta regla refuta la extrapolación más fuerte, no el resultado del ensayo.

### Método que se conserva

1. Antes de añadir ejemplos, escribir las predicciones de cada explicación. Preferir una consulta que separe las que todavía coinciden.
2. Antes de declarar una identificación única, construir deliberadamente una explicación fuera de la lista que reproduzca todas las observaciones.
3. Si existe, buscar un dato que distinga las explicaciones o demostrar qué hipótesis adicional es indispensable.
4. Al transferir el método, comparar el resultado con una estrategia más simple y conservar también los fallos.

### Siguiente ensayo decidido

Aplicar el método a las rectas proyectivas L_A = {[Av:v] | v ∈ ℂ², v ≠ 0} en ℂℙ³. Estudiar si comprobar la incidencia en un número finito de direcciones prefijadas recupera todas las intersecciones. Contrastar el muestreo de direcciones con un criterio algebraico exacto. Delimitar qué se puede deducir de datos de incidencia antes de intentar reconstruir una geometría. La correspondencia clásica se usará como control conocido, sin atribuirle novedad.

Como referencia para el próximo ensayo se usará la exposición de Tim Adamo en [Lectures on twistor theory](https://arxiv.org/abs/1712.02196), sección sobre la correspondencia de incidencia.

### Reproducción del cálculo

Código ejecutable con Python 3. Los valores de la primera comprobación corresponden al compromiso previo y a la revelación del segundo agente.

```python
from collections import Counter
from hashlib import sha256
from itertools import combinations, product

assert sha256(b"R2|rkcoqqbbieogrfiytelrdjnwuvzompmwlliwgq").hexdigest() == (
    "59e1628b1bafbef7632ad44f68dcd0378d818985ac8af9d4f7f74ff1bc40b7bf"
)

def reglas(datos):
    a, b, c, d = datos
    primera = a == c == 0
    segunda = b == d == 0
    extra = (a + 2*b == 0 and c + 2*d == 0)
    return a*d == b*c, primera, primera or segunda, primera or extra

filas = [reglas(x) for x in product((-1, 0, 1), repeat=4)]
print(Counter(fila[:3] for fila in filas))
assert sum(len(set(zip(f[:3], g[:3]))) == 3
           for f, g in combinations(filas, 2)) == 128
assert all(f[1] == f[3] for f in filas)
assert reglas((2, -1, 0, 0))[1::2] == (False, True)
```

## 002 · 19 de diciembre de 2026 · ¿Qué observación decide la incidencia de dos rectas?

En la carta de gráficas de ℂℙ³, dos rectas se cortan si y solo si det(A−B) = 0, contando la coincidencia como incidencia. Para matrices ocultas, preguntar en cada dirección si (A−B)v = 0 falla en general incluso con adaptación determinista finita. En cambio, cuatro intensidades exactas ‖(A−B)v‖² bien elegidas son necesarias y suficientes en el peor caso para matrices complejas 2 × 2 sin traza de Gram conocida. La prueba compara la identidad con una matriz singular indistinguible en tres consultas.

**Evidencia.** En 625 matrices, las mismas cuatro direcciones detectaron 96 de 144 cruces puntuales por ceros y los 144 por polarización. La comprobación exterior coincidió en todos los casos. Todas las direcciones reales juntas pueden omitir una fase. La intensidad tampoco determina por sí sola la posición del cruce. Con ruido arbitrariamente pequeño falla la clasificación universal sin una separación prometida.

**Decisión.** Buscar primero pares indistinguibles y cambiar qué se mide antes de aumentar la muestra. En el ensayo 003 se compararán las cuatro sondas normalizadas con un tetraedro para distinguir rango deficiente de un autovalor mínimo ≥ γ bajo error absoluto ≤ ε.

[Demostraciones, controles y fuentes](ensayos/002/README.md) · [Pruebas](pruebas/test_ensayo_002.py)

## 003 · 20 de diciembre de 2026 · Umbral de ruido en la incidencia twistorial

Con cuatro sondas unitarias fijas y errores absolutos ≤ ε, se distingue λmín(G) = 0 de λmín(G) ≥ γ en todas las entradas prometidas si y solo si γ > 2Kε. K mide cuánto puede amplificar el diseño un error de lectura en norma de operador. Sin conocer la traza, el tetraedro regular es óptimo y exige γ > 4ε. La polarización normalizada exige γ > (2 + 4√2)ε. La igualdad permite datos ambiguos. Para ε = 1 y γ = 4, las lecturas tetraédricas (5,3,3,3) son compatibles tanto con 6P₁ como con 4I, donde P₁ proyecta sobre la primera sonda.

**Control y decisión.** Se calcularon los 16 vértices del cubo de errores por diseño. Al fijar la traza ≥ 2γ, ambos umbrales pasan a γ > 2√3 ε. Se conserva el método de construir un par extremo y repetir el análisis al eliminar un parámetro desconocido. La cota de interpolación tiene antecedentes en Nevskii. El ensayo 004 buscará el mejor conjunto de cuatro ejes con traza conocida, incluyendo un polo y tres ejes ecuatoriales.

[Prueba y referencias](ensayos/003/README.md) · [Datos](ensayos/003/vertices.csv) · [Código](ensayos/003/calculo.py) · [Controles](pruebas/test_ensayo_003.py)

## 004 · 21 de diciembre de 2026 · Cuatro ejes con traza conocida

Con traza exacta T ≥ 2γ > 0, el diseño óptimo de cuatro sondas fijas es un polo y tres ejes ecuatoriales separados 60°. La distancia mínima entre datos ideales es γ√(3/7) en norma infinito. Se garantiza decidir la incidencia si y solo si γ > 2√(7/3) ε. A igualdad hay colisión. El supremo de ruido admisible supera al del tetraedro en un 13,39 %. Fowler, Tarnai y Gáspár ya conjeturaron esta bipirámide hexagonal en 2002.

**Control y decisión.** La prueba divide los casos por la dependencia lineal de los cuatro vectores. Se comprobaron cinco diseños, 210 cuaternas racionales y una colisión con espinores. Inclinar el polo o subir el ecuador en los ejemplos empeoró el margen. Conviene identificar las simetrías que introduce el dato conocido antes de optimizar. El ensayo 005 determinará cuándo cambia la comparación si la semitraza tiene error δ y se permite invertir ejes.

[Demostración y fuentes](ensayos/004/README.md) · [Datos](ensayos/004/datos.csv) · [Código](ensayos/004/calculo.py) · [Pruebas](pruebas/test_ensayo_004.py)

## 005 · 22 de diciembre de 2026 · Incidencia con semitraza incierta

Con error δ de semitraza, error ε > 0 por intensidad y d = δ/ε, la bipirámide ecuatorial del 004 supera al tetraedro hasta d ≈ 0,112709. Invertir una ecuatorial reduce el cruce a 0,080919. Al optimizar la altura común del trío se desplaza a 0,119787. El óptimo se demostró entre un polo y tres sondas de igual altura espaciadas 120° para 0 ≤ d ≤ 1/6. Queda abierta la comparación general.

**Control y decisión.** Para ε = 1, δ = 7/60 y γ = 3,46, elevar el trío a 1/12 garantiza decidir donde fallan los dos diseños originales. Se comprobaron 48 casos por vértices racionales y una colisión con espinores. Preservar el error común evita sumar cuatro perturbaciones incompatibles. El ensayo 006 examinará si el óptimo a d = 7/60 resiste perturbaciones asimétricas de alturas y azimuts.

[Demostración y fuentes](ensayos/005/README.md) · [Datos](ensayos/005/datos.csv) · [Código](ensayos/005/calculo.py) · [Pruebas](pruebas/test_ensayo_005.py)
