# --------------------------------------------------------------------------
#          FUNCIÓN PARA GENERAR TEXTO USANDO UN MODELO DE MARKOV
# --------------------------------------------------------------------------
# Descripción:
# El objetivo es usar el modelo de Markov que creamos anteriormente para
# generar texto nuevo que imite el estilo del original. La función elegirá
# palabras sucesivas basándose en las probabilidades del modelo.
#
# Instrucciones para el estudiante:
# 1. Importa el módulo `random`.
# 2. Completa la función `generar_texto`.
# 3. Inicializa una lista con la `palabra_inicial`. Esta será tu frase.
# 4. Usa un bucle `for` que se repita `longitud - 1` veces (ya que ya
#    tenemos la primera palabra).
# 5. En cada iteración, obtén la última palabra de tu lista de frases.
# 6. Comprueba si esa última palabra existe como clave en el `modelo`.
#    - Si existe, usa `random.choice()` para seleccionar una palabra al azar
#      de la lista de posibles siguientes palabras.
#    - Añade la palabra elegida a tu lista de frases.
#    - Si no existe, detén el bucle (usa `break`).
# 7. Al final, une la lista de palabras en una sola cadena de texto
#    separada por espacios y devuélvela.
# --------------------------------------------------------------------------

# TODO: Paso 1. Importa el módulo random.

import random

# Se incluye la función del ejercicio anterior como ayuda.


def construir_modelo_markov(texto):
    # TODO: Usa el modelo de Markov para construir un diccionario
    # que desarrollaste en el ejercicio anterior.

    texto_limpio = texto.lower().replace('.', '').replace(',', '')
    palabras = texto_limpio.split()

    modelo = {}

    for i in range(len(palabras) - 1):
        palabra_actual = palabras[i]
        palabra_siguiente = palabras[i + 1]

        if palabra_actual in modelo:
            modelo[palabra_actual].append(palabra_siguiente)
        else:
            modelo[palabra_actual] = [palabra_siguiente]
    return modelo


def generar_texto(modelo, palabra_inicial, longitud):
    
    """
    Genera texto nuevo a partir de un modelo de Markov.

    Args:
      modelo (dict): El modelo de Markov.
      palabra_inicial (str): La palabra para comenzar la generación.
      longitud (int): El número de palabras que tendrá el texto generado.

    Returns:
      str: Una cadena de texto generada.
    """
    # TODO: Paso 2. Inicializa la frase con la palabra inicial.
    
    frase_generada = [palabra_inicial]

    # TODO: Paso 3. Itera para generar el resto de las palabras.

    for _ in range(longitud - 1):

    # TODO: Paso 4. Obtén la última palabra de la frase.
    
      ultima_palabra = frase_generada[-1]


    # TODO: Paso 5. Comprueba si la última palabra está en el modelo.

      if ultima_palabra in modelo:
          
    # TODO: Paso 6. Elige una palabra siguiente al azar y añádela.

        palabra_siguiente = random.choice(modelo[ultima_palabra])
        frase_generada.append(palabra_siguiente)
    
      else:
          
    # TODO: Paso 7. Si no está, rompe el bucle.
    
        break

    # TODO: Paso 8. Une la lista de palabras en una cadena y devuélvela.
    
    return " ".join(frase_generada)


# --- Bloque para probar tu función ---
if __name__ == "__main__":
    texto_base = "un pez nada. otro pez tambien nada. el pez es azul. el agua es clara."
    modelo = construir_modelo_markov(texto_base)

    print(f"Modelo construido: {modelo}")

    texto_generado = generar_texto(modelo, "pez", 10)
    print(f"\nTexto generado comenzando con 'pez':\n'{texto_generado}'")
# --- Fin del bloque de prueba ---
# --------------------------------------------------------------------------
