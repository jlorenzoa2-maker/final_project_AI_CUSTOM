---

## Prompt 5: Artefactos SDD, BDD y TDD

Fecha: 12 de junio de 2026

Objetivo del prompt:
Crear los artefactos técnicos SDD, BDD y TDD requeridos por el examen.

Prompt usado:
"Sigamos con el diseño SDD/BDD/TDD antes de programar."

Resumen de la respuesta recibida:
La IA propuso documentación técnica para describir el diseño del módulo CAG, escenarios BDD y estrategia de pruebas TDD.

Decisión humana tomada:
Decidí documentar primero el diseño y los escenarios esperados antes de modificar código, para mantener claridad arquitectónica y cumplir con el proceso solicitado.

Cambios realizados en el proyecto:
Se crearon los archivos docs/SDD.md, docs/BDD.md y docs/TDD.md.

Verificación aplicada:
Se revisará con git status que los archivos estén detectados antes de realizar el commit correspondiente.

---

## Prompt 6: Implementación del módulo CAG

Fecha: 12 de junio de 2026

Objetivo del prompt:
Implementar el módulo CAG requerido por el examen para guardar, recuperar y utilizar contexto persistente en respuestas posteriores.

Prompt usado:
"Revisemos las pruebas de validación y dime exactamente qué código debo implementar en context_store.py, cag.py y assistant.py."

Resumen de la respuesta recibida:
La IA ayudó a interpretar las pruebas de validación del proyecto. Se identificó que el sistema debía cumplir con POST /api/context, GET /api/context?user_id=... y POST /api/ask utilizando contexto guardado para influir en respuestas posteriores.

Decisión humana tomada:
Decidí implementar una solución sencilla y mantenible usando almacenamiento local en JSON, separando la responsabilidad de almacenamiento en ContextStore y la lógica de aplicación de contexto en el módulo CAG.

Cambios realizados en el proyecto:
Se modificaron backend/context_store.py, backend/cag.py y backend/assistant.py para guardar contexto, recuperarlo y usarlo en respuestas del asistente.

Verificación aplicada:
Se ejecutó ./scripts/run_base_tests.sh y las pruebas base pasaron correctamente. Luego se ejecutó ./test.sh y las pruebas de validación CAG también pasaron correctamente con resultado OK.



---

## Prompt 7: Pruebas propias del módulo CAG

Fecha: 12 de junio de 2026

Objetivo del prompt:
Agregar pruebas propias para validar el funcionamiento del módulo CAG implementado.

Prompt usado:
"Ahora toca agregar pruebas propias para el módulo CAG."

Resumen de la respuesta recibida:
La IA propuso una prueba personalizada usando unittest para validar que ContextStore guarda y recupera contexto, y que apply_context agrega el contexto a la respuesta final.

Decisión humana tomada:
Decidí agregar pruebas propias separadas de las pruebas base y de validación del profesor para evidenciar que la integración CAG fue verificada de forma independiente.

Cambios realizados en el proyecto:
Se creó el archivo tests/test_cag_custom.py con pruebas para almacenamiento, recuperación y uso de contexto.

Verificación aplicada:
Se ejecutó python3 -m unittest tests/test_cag_custom.py y las pruebas finalizaron correctamente.

---

## Prompt 8: README final y cierre del Sprint 2

Fecha: 12 de junio de 2026

Objetivo del prompt:
Actualizar el README final del proyecto y cerrar la documentación del Sprint 2 después de validar la implementación CAG.

Prompt usado:
"Sigamos con el README final y el cierre del Sprint 2."

Resumen de la respuesta recibida:
La IA propuso una estructura final para README.md, incluyendo descripción del proyecto, integración CAG, endpoints, pruebas, evidencias, Scrum, artefactos SDD/BDD/TDD y explicación técnica breve. También propuso actualizar el Sprint 2 como completado.

Decisión humana tomada:
Decidí actualizar la documentación final después de comprobar que las pruebas base, pruebas propias y validación final funcionaban correctamente.

Cambios realizados en el proyecto:
Se actualizó README.md y docs/scrum/sprint-2.md con el estado final de la implementación y las pruebas ejecutadas.

Verificación aplicada:
Se verificó previamente que la validación final mostrara resultados OK en pruebas base, pruebas propias y validación CAG.
