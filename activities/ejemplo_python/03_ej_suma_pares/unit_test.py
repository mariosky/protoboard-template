class Test(unittest.TestCase):
    def test_suma_pares_basica(self):
        """Suma correctamente los enteros pares sin mutar la lista original"""
        datos = [1, 2, 3, 4, 6]
        self.assertEqual(sumar_pares(datos), 12)
        self.assertEqual(datos, [1, 2, 3, 4, 6])

    def test_sin_pares_y_vacia(self):
        """Devuelve 0 cuando no hay pares o la lista está vacía"""
        self.assertEqual(sumar_pares([1, 3, 5]), 0)
        self.assertEqual(sumar_pares([]), 0)

    def test_enteros_negativos(self):
        """Maneja correctamente números pares negativos"""
        self.assertEqual(sumar_pares([-4, 2, 3]), -2)
