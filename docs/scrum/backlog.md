\# Backlog del proyecto



\## Proyecto



Integración de un módulo CAG (Context-Augmented Generation) en el proyecto base de Inteligencia Artificial.



\## Objetivo general



Agregar capacidad de contexto persistente al sistema para que pueda guardar, recuperar y utilizar información previa del usuario o del sistema, mejorando las respuestas posteriores del flujo RAG existente.



\## Product Backlog



| ID    | Historia de usuario                                                                                                               | Prioridad | Criterio de aceptación                                                                                            |

| ----- | --------------------------------------------------------------------------------------------------------------------------------- | --------- | ----------------------------------------------------------------------------------------------------------------- |

| HU-01 | Como estudiante, quiero ejecutar las pruebas base antes de modificar el proyecto para confirmar el estado inicial del sistema.    | Alta      | Las pruebas base se ejecutan correctamente y se guarda evidencia en docs/evidencias/.                             |

| HU-02 | Como estudiante, quiero documentar el proceso con Scrum para evidenciar planificación, ejecución y cierre del trabajo.            | Alta      | Existe documentación de backlog, sprint 1, sprint 2 y cierre de sprints.                                          |

| HU-03 | Como usuario del sistema, quiero que el sistema pueda guardar contexto relevante de mis interacciones para utilizarlo después.    | Alta      | El sistema permite almacenar entradas de contexto de forma persistente.                                           |

| HU-04 | Como usuario del sistema, quiero que el sistema recupere contexto previo cuando realizo una nueva consulta.                       | Alta      | El sistema puede consultar contexto guardado anteriormente.                                                       |

| HU-05 | Como usuario del sistema, quiero que el contexto recuperado se combine con la respuesta del sistema para mejorar la generación.   | Alta      | La respuesta generada utiliza información de contexto y conocimiento recuperado.                                  |

| HU-06 | Como estudiante, quiero agregar pruebas propias para validar el módulo CAG.                                                       | Alta      | Existen pruebas que validan guardado, recuperación y uso del contexto.                                            |

| HU-07 | Como estudiante, quiero documentar SDD, BDD y TDD para demostrar diseño, comportamiento esperado y desarrollo guiado por pruebas. | Media     | Existen artefactos documentales completos en docs/.                                                               |

| HU-08 | Como estudiante, quiero actualizar el README final para explicar instalación, ejecución, pruebas y solución implementada.         | Media     | README.md describe claramente el proyecto, CAG, pruebas y evidencias.                                             |

| HU-09 | Como estudiante, quiero registrar el uso de IA en PROMPTS.md para cumplir el criterio de integridad.                              | Alta      | PROMPTS.md contiene entradas cronológicas con objetivo, prompt, resumen, decisión humana, cambios y verificación. |

| HU-10 | Como estudiante, quiero crear un Pull Request dentro del fork y fusionarlo a main para evidenciar el proceso de integración.      | Alta      | Existe evidencia del Pull Request y del merge hacia main.                                                         |



\## Criterios generales de finalización



\* El fork público contiene código modificado y documentación completa.

\* Las pruebas base y pruebas propias se ejecutan correctamente.

\* La integración CAG guarda, recupera y utiliza contexto persistente.

\* El repositorio contiene evidencias en docs/evidencias/.

\* El README.md final permite comprender y ejecutar el proyecto.

\* El PROMPTS.md registra el uso de IA de forma cronológica.



