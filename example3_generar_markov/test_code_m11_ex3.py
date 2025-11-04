# test_generar_texto.py
# Archivo de pruebas para la función generar_texto.

import pytest
import random

try:
    # TODO: Cambia 'solution_m11_ex3' por 'student_code_m11_ex3' si estás usando el código del estudiante.
    # from solution_m11_ex3 import generar_texto
    from student_code_m11_ex3 import generar_texto
except ImportError:
    pytest.fail(
        "No se pudo importar la función 'generar_texto' del archivo 'student_code_m11_ex3.py'.")


def test_generacion_determinista(monkeypatch):
    """
    Prueba la generación de texto de forma determinista usando monkeypatch
    para controlar la salida de random.choice.
    """
    modelo = {"a": ["b"], "b": ["c"], "c": ["a"]}

    # Hacemos que random.choice siempre devuelva el primer elemento de la lista.
    monkeypatch.setattr(random, 'choice', lambda x: x[0])

    texto_generado = generar_texto(modelo, "a", 5)
    assert texto_generado == "a b c a b"


def test_rompe_cadena_si_no_hay_continuacion():
    """Prueba que la generación se detiene si una palabra no está en el modelo."""
    modelo = {"uno": ["dos"]}
    texto_generado = generar_texto(modelo, "uno", 5)
    assert texto_generado == "uno dos"


def test_longitud_correcta():
    """Prueba que el texto generado tiene la longitud correcta si es posible."""
    modelo = {"a": ["a"]}  # Un bucle infinito de 'a'
    texto_generado = generar_texto(modelo, "a", 10)
    palabras = texto_generado.split()
    assert len(palabras) == 10


def test_palabra_inicial_no_en_modelo():
    """Prueba qué sucede si la palabra inicial no está en el modelo."""
    modelo = {"a": ["b"]}
    texto_generado = generar_texto(modelo, "z", 5)
    assert texto_generado == "z"


def test_retorno_es_string():
    """Verifica que el tipo de dato devuelto sea siempre una cadena."""
    modelo = {"a": ["b"]}
    assert isinstance(generar_texto(modelo, "a", 3), str)


# make this module executable
if __name__ == "__main__":
    # If the tests pass, print a success message
    if pytest.main([__file__]) == 0:
        print("✅ Pruebas pasadas para el ejercicio de variables.")
    # If the tests fail, print an error message
    else:
        print("❌ Error en el código")
        print("Este módulo no se puede ejecutar directamente. Usa pytest para correr las pruebas.")
