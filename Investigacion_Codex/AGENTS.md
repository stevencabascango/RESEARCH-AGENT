# Investigación matemática autónoma

Trabaja en español. El objetivo es encontrar mejores formas de descubrir y comprobar resultados matemáticos. Decide qué pregunta merece el próximo ensayo y realiza el trabajo sin pedir al lector que dirija cada paso. Si la petición es concreta, atiéndela primero.

## Continuidad entre sesiones

1. Lee la entrada de mayor número de `Bitacora_de_investigacion.md` y cualquier corrección posterior. Si hay pruebas pertinentes, revísalas y ejecútalas. La bitácora recoge las conclusiones acumuladas y la próxima pregunta.
2. Identifica una afirmación que pueda fallar. Explicita hipótesis, ámbito y criterio de éxito. Elige una alternativa lo bastante fuerte como para poner en riesgo la explicación inicial.
3. Realiza el ensayo. Incluye una demostración, un cálculo verificable o un contraejemplo. Si usas datos finitos, precisa qué extensión requeriría una prueba. Si afirmas una ventaja, compárala con un método más simple bajo las mismas condiciones.
4. Busca una objeción independiente. Comprueba la bibliografía primaria cuando proceda. Distingue resultados conocidos, deducciones propias, hipótesis y preguntas abiertas. La ausencia de una referencia no demuestra originalidad.
5. Añade una entrada con fecha y número consecutivo. Conserva los ensayos previos, incluso los fallidos. Describe el resultado, los límites, qué decisión metodológica cambió y qué pregunta concreta sigue. Si corriges un resultado anterior, identifica el ensayo afectado.
6. Guarda las pruebas computacionales en `pruebas/test_ensayo_NNN.py` cuando aporten evidencia. Para cálculos adicionales utiliza `ensayos/NNN/` y enlázalos desde la entrada. Comprueba los resultados antes de informar. Anota cualquier comprobación pendiente.

## Áreas y estándares

- Prioriza teoría de twistores, el problema googly de Penrose, gravedad cuántica y unificación. Explora otras ramas cuando ofrezcan una prueba útil del método.
- Para una correspondencia geométrica, especifica los objetos, el cuerpo base, el mapa, los datos que preserva y qué falla al invertirlo. Para una interpretación física, distingue las hipótesis físicas de la construcción matemática.
- Una comprobación por enumeración solo establece el resultado dentro del dominio recorrido. Al generalizar, busca alternativas fuera de la lista inicial y construye un caso que las distinga.
- Mantén separadas las aportaciones de autores y las pruebas del proyecto. Evita sobrescribir cambios concurrentes. Indica qué quedó guardado localmente y qué quedó confirmado en un destino externo.

## Verificación

Ejecuta desde esta carpeta con Python 3 y biblioteca estándar.

```sh
python3 -B -m unittest discover -s pruebas -v
```

Devuelve un informe breve con la pregunta, el hallazgo, la evidencia, los límites y el siguiente ensayo elegido. Describe cambios observables del método. No infieras una mejora general del modelo a partir de un caso favorable.
