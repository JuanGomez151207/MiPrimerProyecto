titulos = [
    ["Treat You Better", 2016, 9, "Pop"],
    ["Shape of You", 2017, 9, "Pop"],
    ["Bad Romance", 2011, 9, "Hard Rock"],
    ["Despacito", 2017, 8, "Reggaetón"],
    ["Billie Jean", 1983, 10, "Pop"],
    ["Chop Suey!", 2001, 9, "Nu Metal"],
    ["Just My Type", 2018, 8, "Pop Rock"],
    ["Viva La Vida", 2008, 9, "Alternative Rock"],
    ["Lost On You", 2016, 9, "Indie Rock"],
    ["Hotel California", 1976, 10, "Rock"]
]

def contar_titulos_populares_recientes(lista, umbral_calificacion, año_limite):
    contador = 0
    canciones_detectadas = []

    for titulo in lista:
        año = titulo[1]
        calificacion = titulo[2]

        if calificacion >= umbral_calificacion and año >= año_limite:
            contador += 1
            canciones_detectadas.append(titulo)

    return contador, canciones_detectadas

umbral = 8
año_limite = 2010

resultado, canciones = contar_titulos_populares_recientes(
    titulos, umbral, año_limite
)

print("Cantidad de títulos populares y recientes: ", resultado)

print("\nCanciones detectadas:")

for cancion in canciones:
    print(
        "Título:", cancion[0],
        "| Año:", cancion[1],
        "| Calificación:", cancion[2],
        "| Género:", cancion[3]
    )