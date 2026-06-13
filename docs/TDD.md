\# TDD - Test Driven Development



\## Objetivo



Aplicar un enfoque guiado por pruebas para implementar el módulo CAG de forma controlada y verificable.



\## Estrategia TDD



La implementación se realizará siguiendo el ciclo:



```text

Red → Green → Refactor

```



\## Ciclo 1: Guardar contexto



\### Red



Crear una prueba que falle inicialmente porque el sistema todavía no tiene implementado el almacenamiento de contexto.



Prueba esperada:



\* Al enviar una entrada de contexto, el sistema debe guardarla en un archivo persistente.



\### Green



Implementar una clase o función mínima que permita guardar contexto en un archivo JSON.



\### Refactor



Separar responsabilidades en un componente de almacenamiento llamado ContextStore.



\---



\## Ciclo 2: Recuperar contexto



\### Red



Crear una prueba que verifique que el sistema puede recuperar contexto previamente guardado.



Prueba esperada:



\* Si existe contexto almacenado, el sistema debe devolverlo en una consulta posterior.



\### Green



Implementar lectura del archivo JSON y retorno de las entradas guardadas.



\### Refactor



Agregar manejo básico cuando el archivo no exista o esté vacío.



\---



\## Ciclo 3: Construir contexto aumentado



\### Red



Crear una prueba que valide que el servicio CAG construye un bloque de contexto combinando memoria previa y consulta actual.



Prueba esperada:



\* El texto aumentado debe incluir información previa y la consulta nueva.



\### Green



Implementar CAGService con una función para construir el contexto aumentado.



\### Refactor



Mejorar nombres de métodos y separar almacenamiento de lógica de servicio.



\---



\## Ciclo 4: Integración con flujo existente



\### Red



Crear una prueba que valide que una respuesta posterior puede usar contexto guardado.



Prueba esperada:



\* Después de guardar un contexto inicial, una consulta posterior debe incluir ese contexto en el flujo de respuesta.



\### Green



Conectar el módulo CAG con el backend existente sin eliminar la lógica RAG base.



\### Refactor



Mantener compatibilidad con pruebas base y evitar cambios innecesarios en el proyecto original.



\---



\## Pruebas propias esperadas



| Prueba                       | Propósito                                                          |

| ---------------------------- | ------------------------------------------------------------------ |

| test\_save\_context            | Validar que se guarda contexto.                                    |

| test\_get\_context             | Validar que se recupera contexto.                                  |

| test\_build\_augmented\_context | Validar que se construye contexto aumentado.                       |

| test\_context\_is\_persistent   | Validar que el contexto permanece disponible después de guardarse. |



\## Validación final



Al terminar la implementación, se ejecutarán:



```bash

./scripts/run\_base\_tests.sh

```



y:



```bash

./test.sh

```



El resultado se documentará con capturas dentro de docs/evidencias/.



