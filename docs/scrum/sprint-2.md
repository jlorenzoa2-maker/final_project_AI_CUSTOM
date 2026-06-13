\# Sprint 2: Implementación CAG, pruebas y cierre



\## Objetivo del sprint



Implementar el módulo CAG, agregar pruebas propias, actualizar la documentación final, validar el funcionamiento y preparar el Pull Request hacia main.



\## Duración



Sprint académico corto para la segunda fase del examen final.



\## Historias incluidas



\* HU-03: Guardar contexto relevante de las interacciones.

\* HU-04: Recuperar contexto previo.

\* HU-05: Usar contexto recuperado para mejorar respuestas.

\* HU-06: Agregar pruebas propias del módulo CAG.

\* HU-08: Actualizar README final.

\* HU-10: Crear Pull Request y fusionarlo hacia main.



\## Tareas ejecutadas



| ID  | Tarea                                                            | Estado     |

| --- | ---------------------------------------------------------------- | ---------- |

| T1  | Revisar estructura del backend y flujo RAG existente.            | Completado |

| T2  | Crear módulo de almacenamiento de contexto.                      | Completado |

| T3  | Crear servicio CAG para guardar, recuperar y construir contexto. | Completado |

| T4  | Integrar CAG con el flujo de respuesta existente.                | Completado |

| T5  | Agregar pruebas propias para guardado de contexto.               | Completado |

| T6  | Agregar pruebas propias para recuperación de contexto.           | Completado |

| T7  | Agregar pruebas propias para uso de contexto en la respuesta.    | Completado |

| T8  | Actualizar README.md final.                                      | Completado |

| T9  | Ejecutar validación final.                                       | Completado |

| T10 | Crear Pull Request, revisarlo y hacer merge a main.              | Pendiente  |



\## Ejecución del sprint



Durante este sprint se implementó el módulo CAG utilizando almacenamiento persistente en JSON. Se modificaron los archivos backend/context\_store.py, backend/cag.py y backend/assistant.py. La solución permite guardar contexto por usuario, recuperarlo y utilizarlo en respuestas posteriores.



Además, se agregó una prueba propia en tests/test\_cag\_custom.py para validar el comportamiento principal del módulo CAG.



\## Evidencias relacionadas



\* docs/evidencias/pruebas-cag-validacion.png

\* docs/evidencias/pruebas-propias-cag.png

\* docs/evidencias/validacion-final.png



\## Resultados de pruebas



Se ejecutaron correctamente:



```bash

./scripts/run\_base\_tests.sh

python3 -m unittest tests/test\_cag\_custom.py

./test.sh

```



Resultados obtenidos:



```text

Pruebas base: OK

Pruebas propias: OK

Validación final CAG: OK

```



\## Cierre del sprint



El sprint cumplió el objetivo técnico principal: implementar CAG sin romper el funcionamiento base del sistema. La validación final confirmó que el sistema cumple con el contrato esperado para guardar, recuperar y usar contexto persistente.



