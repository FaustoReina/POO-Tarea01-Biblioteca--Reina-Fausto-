from faker import Faker
from modelo.libro import Libro
from modelo.estudiante import Estudiante
from modelo.biblioteca import Biblioteca

# Inicializar Faker en inglés (mejor soporte para generación de texto natural)
fake = Faker("en_US")
Faker.seed(42)  # Semilla fija para resultados reproducibles


def generar_titulo() -> str:
    """
    Genera un título de libro dinámicamente combinando:
      [prefijo] + [adjetivo] + [sustantivo] + [sufijo opcional]
    Faker elige cada componente de forma aleatoria e independiente,
    produciendo títulos únicos sin listas preconstruidas.
    """
    prefixes = [
        "The", "A", "In Search of", "Beyond the",
        "Children of", "Rise of the", "Fall of the",
        "Secrets of", "Voices of", "Heart of",
    ]
    adjectives = [
        "Ancient", "Silent", "Golden", "Hidden", "Broken",
        "Lost",    "Dark",   "Last",   "Eternal","Sacred",
        "Forgotten","Hollow","Crimson","Pale",   "Iron",
        "Distant", "Burning","Frozen", "Shattered","Endless",
    ]
    nouns = [
        "Memory",  "Kingdom","Shadow", "Path",   "Storm",
        "Fire",    "Mirror", "Dream",  "Garden", "Secret",
        "Forest",  "River",  "Mountain","Ocean", "Desert",
        "City",    "Empire", "Library","Tower",  "Throne",
    ]
    # Sufijo vacío con mayor probabilidad para títulos más cortos y elegantes
    suffixes = [
        "", "", "", "",
        "of the Fallen", "of Light",    "of Darkness",
        "of the Ages",   "of Silence",  "of the Soul",
    ]

    prefix    = fake.random_element(prefixes)
    adjective = fake.random_element(adjectives)
    noun      = fake.random_element(nouns)
    suffix    = fake.random_element(suffixes)

    title = f"{prefix} {adjective} {noun}"
    if suffix:
        title += f" {suffix}"
    return title


def main():

    # ─── Crear la biblioteca ───
    print("=" * 60)
    print("  SISTEMA DE GESTIÓN DE BIBLIOTECA UNEMI")
    print("=" * 60)

    biblioteca = Biblioteca("Biblioteca Central UNEMI")
    print(f"\n{biblioteca}\n")

    # ─── RF-01: Registrar 100 libros generados con Faker ───
    print("── Registrando 100 libros (generados con Faker) ──")

    libros_generados = []
    titulos_usados   = set()

    for _ in range(100):
        isbn  = fake.isbn13()
        autor = fake.name()

        # Garantizar título único regenerando si hay colisión
        titulo = generar_titulo()
        intentos = 0
        while titulo in titulos_usados and intentos < 50:
            titulo = generar_titulo()
            intentos += 1

        titulos_usados.add(titulo)
        libro = Libro(isbn, titulo, autor)
        biblioteca.registrar_libro(libro)
        libros_generados.append(libro)

    # ─── RF-02: Registrar estudiantes ───
    print("\n── Registrando estudiantes ──")
    est1 = Estudiante("0926400615", "María",   "López",   "Ingeniería en Sistemas")
    est2 = Estudiante("0912345678", "Carlos",  "Ramírez", "Ingeniería Industrial")
    est3 = Estudiante("0934567890", "Ana",     "Torres",  "Administración de Empresas")

    biblioteca.registrar_estudiante(est1)
    biblioteca.registrar_estudiante(est2)
    biblioteca.registrar_estudiante(est3)

    # ─── Estado actual ───
    print(f"\n{biblioteca}\n")

    # ─── RF-03 y RF-04: Realizar préstamos y validar disponibilidad ───
    print("── Realizando préstamos ──")

    libro_a = libros_generados[0]
    libro_b = libros_generados[1]
    libro_c = libros_generados[2]

    resultado = biblioteca.prestar_libro(
        libro_a.isbn, "0926400615", "2026-04-15", "2026-04-29"
    )
    print(resultado)

    resultado = biblioteca.prestar_libro(
        libro_b.isbn, "0926400615", "2026-04-15", "2026-05-01"
    )
    print(resultado)

    resultado = biblioteca.prestar_libro(
        libro_c.isbn, "0912345678", "2026-04-15", "2026-04-22"
    )
    print(resultado)

    # ─── RF-04: Intentar prestar un libro ya prestado (validación) ───
    print("\n── Intentando prestar un libro ya prestado (RF-04) ──")
    resultado = biblioteca.prestar_libro(
        libro_a.isbn, "0912345678", "2026-04-16", "2026-04-30"
    )
    print(resultado)

    # ─── RF-06: Consultar préstamos activos ───
    print("\n── Préstamos activos de María López (RF-06) ──")
    prestamos_maria = biblioteca.consultar_prestamos_activos("0926400615")
    for prestamo in prestamos_maria:
        print(f"  → {prestamo}")

    # ─── RF-05: Devolver un libro ───
    print("\n── Devolviendo un libro (RF-05) ──")
    resultado = biblioteca.devolver_libro(libro_a.isbn, "0926400615")
    print(resultado)

    # ─── Verificar que el libro quedó disponible nuevamente ───
    print(f"\n── Estado del libro devuelto ──")
    print(f"  {libro_a}")

    # ─── Consultar préstamos activos después de devolución ───
    print("\n── Préstamos activos de María López (después de devolución) ──")
    prestamos_maria = biblioteca.consultar_prestamos_activos("0926400615")
    if prestamos_maria:
        for prestamo in prestamos_maria:
            print(f"  → {prestamo}")
    else:
        print("  (Sin préstamos activos)")

    # ─── El libro devuelto ahora puede prestarse a otro estudiante ───
    print("\n── Prestando el libro devuelto a otro estudiante ──")
    resultado = biblioteca.prestar_libro(
        libro_a.isbn, "0912345678", "2026-04-16", "2026-04-30"
    )
    print(resultado)

    # ─── Estado final ───
    print(f"\n{'=' * 60}")
    print(f"  {biblioteca}")
    print(f"{'=' * 60}")


if __name__ == "__main__":
    main()