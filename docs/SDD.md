\# SDD - Software Design Document



\## Proyecto



Integración de CAG (Context-Augmented Generation) en el proyecto base de Inteligencia Artificial.



\## Objetivo del diseño



Agregar un módulo de contexto persistente que permita guardar, recuperar y utilizar información relevante de interacciones previas para complementar el flujo RAG existente.



\## Problema identificado



El sistema base puede responder utilizando una pequeña base documental mediante RAG, pero no conserva contexto persistente del usuario ni del sistema. Esto limita la capacidad de mejorar respuestas posteriores cuando el usuario hace preguntas relacionadas con información ya mencionada.



\## Solución propuesta



Se propone implementar un módulo CAG que funcione como una capa adicional antes de generar la respuesta final. Esta capa permitirá:



\* Guardar contexto relevante proporcionado por el usuario.

\* Recuperar contexto previamente almacenado.

\* Construir un bloque de contexto aumentado.

\* Combinar el contexto recuperado con la consulta actual y la recuperación RAG.



\## Componentes propuestos



\### ContextStore



Responsable de almacenar y recuperar datos de contexto de forma persistente.



Funciones esperadas:



\* Guardar entradas de contexto.

\* Leer entradas existentes.

\* Limpiar contexto cuando sea necesario.

\* Manejar el archivo de almacenamiento.



\### CAGService



Responsable de coordinar la lógica CAG.



Funciones esperadas:



\* Recibir la consulta del usuario.

\* Recuperar contexto previo.

\* Guardar nuevo contexto relevante.

\* Construir un texto aumentado con contexto.

\* Entregar el contexto combinado al flujo de respuesta.



\## Almacenamiento



Para mantener la solución sencilla y compatible con el proyecto base, se utilizará almacenamiento local en formato JSON dentro de la carpeta data/.



Archivo propuesto:



```text

data/context\_memory.json

```



\## Flujo esperado



```text

Usuario realiza consulta

&#x20;       ↓

CAGService revisa contexto previo

&#x20;       ↓

ContextStore recupera memoria persistente

&#x20;       ↓

Sistema combina consulta actual + contexto recuperado

&#x20;       ↓

RAG consulta la base documental

&#x20;       ↓

Sistema genera respuesta usando documentos y contexto

&#x20;       ↓

CAGService guarda contexto relevante para futuras consultas

```



\## Decisiones de diseño



| Decisión                          | Justificación                                                         |

| --------------------------------- | --------------------------------------------------------------------- |

| Usar JSON como almacenamiento     | Es simple, portable y suficiente para el alcance académico.           |

| Separar ContextStore y CAGService | Mejora claridad, mantenibilidad y pruebas unitarias.                  |

| Mantener el flujo RAG existente   | Evita romper funcionalidad base y permite una integración progresiva. |

| Agregar pruebas propias           | Permite validar guardado, recuperación y uso del contexto.            |



\## Riesgos considerados



| Riesgo                        | Mitigación                                            |

| ----------------------------- | ----------------------------------------------------- |

| Duplicar contexto innecesario | Guardar entradas limpias y simples.                   |

| Romper pruebas base           | Ejecutar pruebas base antes y después de implementar. |

| Mezclar responsabilidades     | Separar almacenamiento y servicio CAG.                |

| Falta de evidencia            | Documentar capturas, commits y pruebas.               |



\## Resultado esperado



Al finalizar, el sistema debe poder recordar información previa relevante y utilizarla para mejorar respuestas posteriores, manteniendo claridad arquitectónica y evidencia verificable del proceso.



