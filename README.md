# Examen Final - Inteligencia Artificial

## Proyecto

Integración de CAG (Context-Augmented Generation) en un proyecto monolítico base con frontend, backend y recuperación de conocimiento tipo RAG.

## Descripción general

El proyecto base permite responder preguntas utilizando una pequeña base documental mediante RAG. Sin embargo, inicialmente no conservaba contexto persistente del usuario ni del sistema.

Para resolver esa limitación, se integró un módulo CAG que permite guardar, recuperar y utilizar contexto previo del usuario para mejorar respuestas posteriores.

## Objetivo de la solución

Implementar una capa de contexto persistente que complemente el flujo RAG existente, permitiendo que el sistema recuerde información relevante de usuarios específicos y la utilice en futuras consultas.

## Funcionalidades implementadas

* Guardado de contexto por usuario mediante el endpoint `POST /api/context`.
* Recuperación de contexto por usuario mediante el endpoint `GET /api/context?user_id=...`.
* Uso del contexto guardado en respuestas posteriores mediante el endpoint `POST /api/ask`.
* Almacenamiento persistente local en formato JSON.
* Separación de responsabilidades entre almacenamiento, lógica CAG y generación de respuesta.
* Pruebas propias para validar guardado, recuperación y uso del contexto.
* Documentación Scrum, SDD, BDD, TDD y evidencias del proceso.

## Estructura principal del proyecto

```text
backend/
  assistant.py
  cag.py
  context_store.py
  knowledge.py
  server.py

data/
  knowledge_base.json

docs/
  SDD.md
  BDD.md
  TDD.md
  scrum/
    backlog.md
    sprint-1.md
    sprint-2.md
    cierre-sprints.md
  evidencias/
    pruebas-base.png
    rama-feature-cag.png
    pruebas-cag-validacion.png
    pruebas-propias-cag.png
    validacion-final.png

tests/
  base/
  validation/
  test_cag_custom.py

PROMPTS.md
README.md
test.sh
```

## Integración CAG implementada

La solución se implementó principalmente en tres archivos:

### `backend/context_store.py`

Contiene la clase `ContextStore`, encargada de guardar y recuperar contexto persistente por usuario. Utiliza un archivo JSON local para mantener la información disponible entre consultas.

### `backend/cag.py`

Contiene la función `apply_context`, encargada de tomar el contexto recuperado y aplicarlo sobre la respuesta base generada por el sistema.

### `backend/assistant.py`

Integra el contexto CAG con el flujo existente de respuesta. Primero recupera información documental mediante RAG y luego aplica el contexto persistente del usuario antes de devolver la respuesta final.

## Flujo de funcionamiento

```text
Usuario envía una pregunta
        ↓
El backend revisa el user_id
        ↓
ContextStore recupera contexto previo
        ↓
El sistema consulta la base documental RAG
        ↓
apply_context combina respuesta base + contexto guardado
        ↓
El sistema devuelve respuesta, fuentes y context_used
```

## Endpoints principales

### Guardar contexto

```http
POST /api/context
```

Ejemplo de cuerpo:

```json
{
  "user_id": "ana",
  "key": "preferred_style",
  "value": "explicaciones con analogias"
}
```

Respuesta esperada:

```json
{
  "saved": true
}
```

### Recuperar contexto

```http
GET /api/context?user_id=ana
```

Respuesta esperada:

```json
{
  "user_id": "ana",
  "context": [
    {
      "key": "preferred_style",
      "value": "explicaciones con analogias"
    }
  ]
}
```

### Preguntar usando contexto

```http
POST /api/ask
```

Ejemplo de cuerpo:

```json
{
  "user_id": "luis",
  "question": "Que es CAG?"
}
```

El sistema responde utilizando la base de conocimiento y el contexto previamente guardado para ese usuario.

## Metodología Scrum

El trabajo se organizó en dos sprints académicos.

### Sprint 1

Preparación, análisis inicial, fork público, clonación del repositorio, ejecución de pruebas base, creación de rama de trabajo y documentación inicial.

### Sprint 2

Implementación del módulo CAG, pruebas propias, validación final, actualización documental y preparación del Pull Request.

La documentación completa se encuentra en:

```text
docs/scrum/
```

## Artefactos SDD, BDD y TDD

Los artefactos solicitados se encuentran en:

```text
docs/SDD.md
docs/BDD.md
docs/TDD.md
```

Estos documentos explican el diseño técnico, los escenarios esperados de comportamiento y la estrategia de pruebas aplicada.

## Uso de IA

El uso de IA fue registrado cronológicamente en:

```text
PROMPTS.md
```

Cada entrada incluye objetivo del prompt, prompt utilizado, resumen de respuesta, decisión humana tomada, cambios realizados y verificación aplicada.

## Ejecución de pruebas

### Pruebas base

```bash
./scripts/run_base_tests.sh
```

Resultado obtenido:

```text
Ran 3 tests
OK
```

### Pruebas propias

```bash
python3 -m unittest tests/test_cag_custom.py
```

Resultado obtenido:

```text
Ran 2 tests
OK
```

### Validación final CAG

```bash
./test.sh
```

Resultado obtenido:

```text
Ran 3 tests
OK
```

## Evidencias

Las evidencias del proceso se encuentran en:

```text
docs/evidencias/
```

Incluyen capturas de:

* Ejecución de pruebas base.
* Creación de rama de trabajo.
* Validación CAG.
* Pruebas propias.
* Validación final completa.
* Pull Request y merge hacia main, cuando se complete el proceso.

## Explicación técnica breve

La solución agrega una capa CAG al flujo RAG existente. El sistema ahora puede guardar contexto específico por usuario, recuperarlo en consultas posteriores y utilizarlo para ajustar la respuesta generada. Esto permite que el asistente no responda únicamente con la base documental, sino también tomando en cuenta información previa del usuario.

La implementación se mantuvo simple y mantenible usando almacenamiento local en JSON, una clase separada para persistencia de contexto y una función específica para aplicar el contexto a la respuesta base. Además, se agregaron pruebas propias para validar que el contexto se guarda, se recupera y se utiliza correctamente.

## Estado final

La integración CAG fue implementada correctamente. Las pruebas base, pruebas propias y pruebas de validación final se ejecutaron con resultado satisfactorio.
