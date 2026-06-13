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