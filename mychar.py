def cadena_mas_larga(lista_cadenas):

    """
    Docstring for cadena_mas_larga
    Devuelve la cadena más larga de una lista de cadenas.
    Reglas:
    - Si la lista está vacíla, devuelve "".
    - Si dos o más cadenas tienen la misma longitud máxima se devuelve la primera alfabéticamente.
    - Si la entrada no es válida, lanza TypeError.
    
    :param lista_cadenas: Lista de cadenas
    """

    # Verificamos que la entrda sea realmente una lista
    if not isinstance(lista_cadenas, list):
        raise TypeError("La entrada debe ser una lista.")

    # Si la lista está vacía, devolvemos una cadena vacía
    if not lista_cadenas:
        return ""

    # Validamos que todos los elementos de la lista sean cadena de texto
    for elemento in lista_cadenas:
        if not isinstance(elemento, str):
            raise TypeError("Todos los elementos deben ser cadenas (str).")

    # Calculamos la longitud máxima de todas las cadenas
    max_longitud = max(len(c) for c in lista_cadenas)

    # Nos quedamos solo con las que coinciden con esa longitud máxima
    cadenas_maximas = [c for c in lista_cadenas if len(c) == max_longitud]

    # Devolvemos la primera según orden alfabético
    return sorted(cadenas_maximas)[0]


def main():

    """
    Docstring for main
    Se encarga de la interacción con el usuario-
    """

    print("Introduce 5 palabras:")

    try:
        palabras = []

        # Solicitamos 5 palabras al usuario
        for i in range(5):
            palabra = input(f"Palabra {i+1}: ").strip()
            palabras.append(palabra)

        # Llamamos a la función cadena_mas_larga
        resultado = cadena_mas_larga(palabras)

        # Mostramos el resultado por pantalla
        print("\nLa cadena más larga es:", resultado)

    except TypeError as e:
        # Capturamos los errores lanzados por la función
        print("\nERROR:", e)

# Bloque que ejecuta el programa
if __name__ == "__main__":
    main()
