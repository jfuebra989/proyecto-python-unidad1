import unittest
import random
import string
from mychar import cadena_mas_larga


class Test(unittest.TestCase):

    """
    Docstring for Test
    Clase de pruebas para verificar el comportamiento de la función cadena_mas_larga
    Hereda de unittest.TestCase para poder usar el framework de pruebas.
    """

    # ==========================
    # ENTRADAS VÁLIDAS
    # ==========================

    def test_ejemplo_enunciado(self):
        """
        Docstring for test_ejemplo_enunciado
        Caso exacto del enunciado de la práctica.
        Comprueba que la función devuelve "abcd".
        :param self: Instancia de la clase Test
        """
        lista = ["a", "ab", "abc", "dddd", "abcd"]
        resultado = cadena_mas_larga(lista)
        self.assertEqual(resultado, "abcd")

    def test_una_sola_cadena(self):
        """
        Docstring for test_una_sola_cadena
        Comprueba el comportamiento con una sola cadena en la lista.
        :param self: Instancia de la clase Test
        """
        self.assertEqual(cadena_mas_larga(["hola"]), "hola")

    def test_todas_misma_longitud(self):
        """
        Docstring for test_todas_misma_longitud
        Si todas tienen la misma longitud, debe devolver la primera en orden alfabético.
        :param self: Instancia de la clase Test
        """
        lista = ["bbb", "aaa", "ccc"]
        self.assertEqual(cadena_mas_larga(lista), "aaa")

    def test_empate_longitud(self):
        """
        Docstring for test_empate_longitud
        Si varias tienen la longitud máxima, se devuelve 
        la primera alfabéticamente.
        :param self: Instancia de la clase Test
        """
        lista = ["perro", "gato", "raton", "jirafa"]
        self.assertEqual(cadena_mas_larga(lista), "jirafa")

    def test_con_simbolos_y_numeros(self):
        """
        Docstring for test_con_simbolos_y_numeros
        Asegura que funciona con símbolos y números como cadena.
        :param self: Instancia de la clase Test
        """
        lista = ["abc", "1234", "!@#$%", "abcd"]
        self.assertEqual(cadena_mas_larga(lista), "!@#$%")

    def test_mayusculas_minusculas(self):
        """
        Docstring for test_mayusculas_minusculas
        Verifica el comportamiento con mayúsculas y minúsculas.
        :param self: Instancia de la clase Test
        """
        lista = ["abcd", "Abcd"]
        self.assertEqual(cadena_mas_larga(lista), "Abcd")

    # ==========================
    # ENTRADAS VACÍAS Y LÍMITE
    # ==========================

    def test_lista_vacia(self):
        """
        Docstring for test_lista_vacia
        Comprueba que una lista vacía devuelve una cadena vacía.
        :param self: Instancia de la clase Test
        """
        self.assertEqual(cadena_mas_larga([]), "")

    def test_cadenas_vacias(self):
        """
        Docstring for test_cadenas_vacias
        Prueba el comportamiento con cadenas vacías dentro de la lista.
        :param self: Instancia de la clase Test
        """
        self.assertEqual(cadena_mas_larga(["", "", "a"]), "a")

    def test_cadenas_muy_largas(self):
        """
        Docstring for test_cadenas_muy_largas
        Comprueba que gestiona correctamente cadenas de gran tamaño.
        :param self: Instancia de la clase Test
        """
        corta = "a" * 10
        larga = "b" * 1000
        self.assertEqual(cadena_mas_larga([corta, larga, "xyz"]), larga)

    # ==========================
    # ENTRADAS NO VÁLIDAS
    # ==========================

    def test_entrada_no_es_lista(self):
        """
        Docstring for test_entrada_no_es_lista
        Comprueba que la función lanza TypeError
        si la entrada no es una lista.        
        :param self: Instancia de la clase Test
        """
        with self.assertRaises(TypeError):
            cadena_mas_larga("esto no es una lista")

        with self.assertRaises(TypeError):
            cadena_mas_larga(123)

        with self.assertRaises(TypeError):
            cadena_mas_larga(None)

    def test_lista_con_elementos_no_cadena(self):
        """
        Docstring for test_lista_con_elementos_no_cadena
        Comprueba que la función lanza TypeError 
        si la lista contiene elementos que no son cadenas.
        :param self: Instancia de la clase Test
        """
        with self.assertRaises(TypeError):
            cadena_mas_larga(["hola", 5, "adios"])

        with self.assertRaises(TypeError):
            cadena_mas_larga([True, "texto"])

        with self.assertRaises(TypeError):
            cadena_mas_larga(["ok", None])

    # ==========================
    # TESTS CON DATOS ALEATORIOS
    # ==========================

    def test_listas_aleatorias(self):
        """
        Docstring for test_listas_aleatorias
        Genera datos aleatorios válidos y no válidos.
        :param self: Instancia de la clase Test
        """

        for i in range(100):  # 100 pruebas aleatorias

            tamaño_lista = random.randint(1, 10)
            lista = []
            # Indica si se espera fallo
            contiene_error = False

            # Generamos listas válidas e inválidas
            for _ in range(tamaño_lista):

                # Se elige aleatoriamente el tipo de dato
                tipo = random.choice(["str", "int", "none", "bool"])

                # Dependiendo del tipo indicamos si se espera error o no
                if tipo == "str":
                    longitud = random.randint(0, 10)
                    valor = "".join(
                        random.choice(string.ascii_lowercase)
                        for _ in range(longitud)
                    )

                elif tipo == "int":
                    valor = random.randint(0, 100)
                    contiene_error = True

                elif tipo == "none":
                    valor = None
                    contiene_error = True

                elif tipo == "bool":
                    valor = random.choice([True, False])
                    contiene_error = True

                lista.append(valor)
            
            # Identificamos que caso exacto ha fallado
            with self.subTest(iteracion=i, datos=lista):

                # Mostramos que test aleatorio se lanza                
                print("Subtest con:", lista)
                
                if contiene_error:
                    # Si está marcada como error esperamos un TypeError
                    with self.assertRaises(TypeError, 
                                           msg=f"Se esperaba TypeError con: {lista}"):
                        cadena_mas_larga(lista)
                else:
                    # Si está marcada como válido, 
                    # comprobamos que el resultado es correcto
                    resultado = cadena_mas_larga(lista)
                    self.assertIn(
                        resultado, 
                        lista,
                        msg=f"El resultado '{resultado}' no está en la lista: {lista}"
                    )


if __name__ == "__main__":
    # Ejecución de los test de forma directa
    unittest.main()
