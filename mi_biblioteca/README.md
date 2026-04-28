# Caso de Estudio 01: Sistema de Gestión de Biblioteca Universitaria

| Campo | Detalle |
|---|---|
| **Nombre completo** | Fausto Valentino Reina Oleas |
| **Carrera** | Ingeniería en Software |
| **Semestre** | 4to semestre |
| **Asignatura** | Programación Orientada a Objetos |

---

## Descripción general

Sistema de gestión de préstamos para la Biblioteca Central de la UNEMI, desarrollado
como práctica de Programación Orientada a Objetos en Python. El sistema permite
registrar libros y estudiantes, gestionar préstamos y devoluciones, y consultar el
estado de los préstamos activos.

---

## Estructura del proyecto

```
mi_biblioteca/
├── modelo/
│   ├── persona.py
│   ├── estudiante.py
│   ├── libro.py
│   ├── prestamo.py
│   └── biblioteca.py
├── diagramas/
│   └── diagrama_clases.puml
├── main.py
└── README.md
```

---

## Descripción de cada archivo

### `modelo/persona.py` — Clase base `Persona`
Clase base que representa a cualquier persona dentro del sistema. Contiene los
atributos comunes: cédula, nombre y apellido. Los atributos son privados y se
acceden mediante propiedades (`@property`), aplicando el principio de
**encapsulamiento**.

### `modelo/estudiante.py` — Clase `Estudiante`
Hereda de `Persona` y agrega el atributo `carrera`. Aplica el principio de
**herencia**, reutilizando los atributos de `Persona` mediante `super().__init__()`
sin duplicar código. Sobreescribe `__str__()` para mostrar también la carrera,
lo que ejemplifica **polimorfismo**.

### `modelo/libro.py` — Clase `Libro`
Representa un libro del catálogo. Gestiona su propio estado de disponibilidad
mediante los métodos `prestar()` y `devolver()`, encapsulando la lógica de cambio
de estado. El atributo `_disponible` no puede modificarse directamente desde fuera
de la clase.

### `modelo/prestamo.py` — Clase `Prestamo`
Registra la asociación entre un `Libro` y un `Estudiante` en una fecha determinada.
Contiene la fecha de préstamo, fecha límite de devolución y estado activo. El método
`registrar_devolucion()` coordina el cambio de estado del préstamo y notifica al
libro para que quede disponible nuevamente.

### `modelo/biblioteca.py` — Clase `Biblioteca`
Clase gestora principal del sistema. Administra las listas de libros, estudiantes
y préstamos. Implementa todos los requerimientos funcionales: registrar libros y
estudiantes, realizar y devolver préstamos (con validación de disponibilidad), y
consultar préstamos activos por estudiante. Los métodos `_buscar_libro()` y
`_buscar_estudiante()` son privados, pues son de uso interno exclusivo.

### `diagramas/diagrama_clases.puml` — Diagrama de clases UML
Archivo PlantUML con el diagrama de clases del sistema. Representa visualmente
las cinco clases, sus atributos, métodos, visibilidad (`+`, `-`) y las relaciones
entre ellas (herencia, composición, agregación y asociación) con su cardinalidad.
Se puede visualizar en [PlantUML Online](https://www.plantuml.com/plantuml/uml/).

### `main.py` — Programa principal
Punto de entrada del sistema. Utiliza la librería **Faker** (`en_US`) para generar
automáticamente 100 libros con títulos, autores e ISBNs sin duplicados.

Los títulos se construyen **dinámicamente en tiempo de ejecución** combinando cuatro
listas independientes mediante `fake.random_element()`:

```
[prefijo] + [adjetivo] + [sustantivo] + [sufijo opcional]

Ejemplo: "Rise of the" + "Shattered" + "Mirror" → "Rise of the Shattered Mirror"
         "Heart of"    + "Frozen"    + "Memory" + "of Darkness"
                                     → "Heart of Frozen Memory of Darkness"
```

Ningún título está escrito de antemano: Faker elige cada componente de forma
aleatoria. Un control con `set` garantiza que no se registren títulos repetidos.

---

## Generación de títulos con Faker

Se usa `Faker("en_US")` porque el inglés produce texto natural y gramaticalmente
correcto de forma automática. Faker elige aleatoriamente entre:

| Componente | Ejemplos |
|---|---|
| **Prefijo** | The, A, In Search of, Rise of the, Fall of the, Secrets of… |
| **Adjetivo** | Ancient, Silent, Golden, Hidden, Broken, Lost, Dark, Eternal… |
| **Sustantivo** | Memory, Kingdom, Shadow, Storm, Fire, Mirror, Dream, Empire… |
| **Sufijo** *(opcional)* | of the Fallen, of Light, of Darkness, of the Ages, of Silence… |

Esto produce más de **8 000 combinaciones posibles**, eliminando cualquier
posibilidad de duplicados en 100 libros.

---

## Requerimientos funcionales implementados

| ID | Requerimiento | Clase responsable |
|---|---|---|
| RF-01 | Registrar libros | `Biblioteca.registrar_libro()` |
| RF-02 | Registrar estudiantes | `Biblioteca.registrar_estudiante()` |
| RF-03 | Registrar préstamo | `Biblioteca.prestar_libro()` |
| RF-04 | Validar disponibilidad antes de prestar | `Biblioteca.prestar_libro()` |
| RF-05 | Registrar devolución | `Biblioteca.devolver_libro()` |
| RF-06 | Consultar préstamos activos | `Biblioteca.consultar_prestamos_activos()` |

---

## Pilares de la POO aplicados

| Pilar | Dónde se aplica |
|---|---|
| **Abstracción** | Cada clase modela solo los atributos relevantes para el sistema |
| **Encapsulamiento** | Atributos privados (`_atributo`) accesibles mediante `@property` |
| **Herencia** | `Estudiante` hereda de `Persona` y reutiliza sus atributos |
| **Polimorfismo** | `__str__()` redefinido en cada clase con comportamiento propio |

---

## Relaciones entre clases (UML)

| Relación | Tipo | Descripción |
|---|---|---|
| `Estudiante` → `Persona` | Herencia | Estudiante es un tipo de Persona |
| `Biblioteca` → `Libro` | Composición `1..*` | La biblioteca contiene y gestiona sus libros |
| `Biblioteca` → `Estudiante` | Agregación `0..*` | La biblioteca registra estudiantes |
| `Biblioteca` → `Prestamo` | Composición `0..*` | La biblioteca gestiona todos los préstamos |
| `Prestamo` → `Libro` | Asociación `1` | Un préstamo referencia exactamente un libro |
| `Prestamo` → `Estudiante` | Asociación `1` | Un préstamo referencia exactamente un estudiante |

---

## Instalación y ejecución

**1. Instalar la dependencia:**
```bash
pip install faker
```

**2. Ejecutar desde dentro de la carpeta `mi_biblioteca`:**
```bash
cd mi_biblioteca
python main.py
```

> ⚠️ Es importante ejecutar desde dentro de `mi_biblioteca/` para que los imports
> del paquete `modelo` funcionen correctamente.

---

## Dependencias

| Librería | Versión | Uso |
|---|---|---|
| Python | 3.10+ | Lenguaje base |
| Faker | Última | Generación automática de datos de prueba (títulos, autores, ISBNs) |
