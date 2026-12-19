# Investigación matemática para Codex

La pregunta central es cómo elegir pruebas que permitan distinguir explicaciones rivales y detectar cuándo la lista de explicaciones es insuficiente.

## Cómo continuar

Abre la carpeta que contiene este archivo como proyecto en Codex. Si ya estás en un repositorio mayor, trabaja dentro de esta carpeta. Una instrucción para retomar el trabajo es la siguiente.

> Lee AGENTS.md y la última entrada de la bitácora. Reproduce las comprobaciones pertinentes, desarrolla el siguiente ensayo pendiente y prueba la objeción más fuerte que encuentres. Guarda los resultados y elige la próxima pregunta.

| Archivo | Contenido |
| --- | --- |
| [Bitácora](Bitacora_de_investigacion.md) | Historial de preguntas, pruebas, correcciones y próximas decisiones |
| [Instrucciones](AGENTS.md) | Método de trabajo para cada nueva sesión |
| [Pruebas del ensayo 001](pruebas/test_ensayo_001.py) | Identificación, conteo exhaustivo, contraejemplo y ampliación del dominio |

## Reproducir el punto de partida

Desde esta carpeta, con Python 3 y sin instalar paquetes adicionales, ejecuta

```sh
python3 -B -m unittest discover -s pruebas -v
```

En Windows también puedes sustituir `python3` por `py -3`. El ensayo 001 incluye cinco pruebas. Entre 3 240 parejas de matrices, 128 distinguen tres candidatas. Una cuarta regla reproduce todas las respuestas de la segunda en el dominio de 81 matrices y discrepa al ampliarlo. La bitácora contiene la prueba general y aclara los límites de la enumeración.

## Trabajo en más de un equipo

Una copia descargada refleja el estado de su fecha de exportación. Para incorporar resultados posteriores, conserva tus cambios de trabajo y compara la última entrada con la versión actual. Si hay dos ensayos con el mismo número, conserva ambos y renumera el más reciente junto con sus referencias y pruebas.
