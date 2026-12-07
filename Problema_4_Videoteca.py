# Orden de cada fila: título, año, calificación y género
catalogo = [
    ["Up", 2009, 9, "Animación"],
    ["¿Y dónde están las rubias?", 2004, 8, "Comedia"],
    ["Mi villano favorito", 2010, 8, "Animación"],
    ["Los Avengers", 2012, 9, "Acción"],
    ["Encanto", 2021, 8, "Animación"],
    ["Coco", 2017, 10, "Animación"],
    ["Intensa-Mente 2", 2024, 9, "Animación"],
]

print("Películas en el catálogo:", len(catalogo))
def contar_peliculas(catalogo, anio_minimo, nota_minima):
    total = 0
    for titulo, anio, nota, genero in catalogo:
        if anio >= anio_minimo and nota >= nota_minima:
            total += 1
    return total

resultado = contar_peliculas(catalogo, 2020, 8)
print("Películas que cumplen ambos criterios:", resultado)