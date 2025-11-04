# test_modelo_markov.py
# Archivo de pruebas para la función construir_modelo_markov.

import pytest

try:
    # TODO: Cambia 'solution_m11_ex2' por 'student_code_m11_ex2' si estás usando el código del estudiante.
    # from solution_m11_ex2 import construir_modelo_markov
    from student_code_m11_ex2 import construir_modelo_markov
except ImportError:
    pytest.fail(
        "No se pudo importar la función 'construir_modelo_markov' del archivo 'student_code_m11_ex2.py'.")


def test_texto_simple():
    """Prueba un texto simple y predecible."""
    texto = "uno dos tres"
    esperado = {"uno": ["dos"], "dos": ["tres"]}
    assert construir_modelo_markov(texto) == esperado


def test_patron_repetido():
    """Prueba un texto con patrones que se repiten."""
    texto = "a b c a b d"
    esperado = {"a": ["b", "b"], "b": ["c", "d"], "c": ["a"]}
    assert construir_modelo_markov(texto) == esperado


def test_ignora_mayusculas_y_puntuacion():
    """Prueba que el modelo se construye correctamente ignorando mayúsculas y puntuación."""
    texto = "El perro corre. El gato corre."
    esperado = {"el": ["perro", "gato"], "perro": [
        "corre"], "corre": ["el"], "gato": ["corre"]}
    assert construir_modelo_markov(texto) == esperado


def test_texto_corto():
    """Prueba un texto demasiado corto para formar pares."""
    assert construir_modelo_markov("hola") == {}
    assert construir_modelo_markov("") == {}


def test_ultima_palabra_no_es_clave():
    """Verifica que la última palabra del texto no aparece como clave en el modelo."""
    modelo = construir_modelo_markov("uno dos tres")
    assert "tres" not in modelo


# make this module executable
if __name__ == "__main__":
    # If the tests pass, print a success message
    if pytest.main([__file__]) == 0:
        print("✅ Pruebas pasadas para el ejercicio de variables.")
    # If the tests fail, print an error message
    else:
        print("❌ Error en el código")
        print("Este módulo no se puede ejecutar directamente. Usa pytest para correr las pruebas.")
