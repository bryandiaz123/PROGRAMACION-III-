"""
===========================================================
TEXT ANALYZER
Analizador de Texto con Estructuras Básicas
Python 3.12+
===========================================================

Incluye:
- Entrada por archivo o consola
- Normalización manual (sin NLP externo)
- Tokenización
- Uso de dict y set
- OOP con clase TextAnalyzer
- Manejo de excepciones
- Reporte detallado
- Consultas interactivas
- Pruebas mínimas con asserts
===========================================================
"""

# ===========================================================
# IMPORTS
# ===========================================================

import os


# ===========================================================
# FUNCIONES DE NORMALIZACIÓN Y TOKENIZACIÓN
# ===========================================================

def normalize_text(text: str) -> str:
    """
    Normaliza el texto:
    - Convierte a minúsculas
    - Elimina puntuación común
    - Elimina espacios extra
    - Mantiene letras y números
    """

    if not isinstance(text, str):
        raise TypeError("El texto debe ser una cadena.")

    # Convertir a minúsculas
    text = text.lower()

    # Puntuación a eliminar
    punctuation = '.,;:!?()[]{}"\''

    cleaned_chars = []

    for char in text:
        if char in punctuation:
            continue
        cleaned_chars.append(char)

    cleaned_text = "".join(cleaned_chars)

    # Eliminar espacios extra
    cleaned_text = " ".join(cleaned_text.split())

    return cleaned_text


def tokenize(text: str) -> list[str]:
    """
    Divide el texto en tokens usando espacios.
    """
    if not text:
        return []

    return text.split()


# ===========================================================
# CLASE PRINCIPAL
# ===========================================================

class TextAnalyzer:
    """
    Clase principal que encapsula todo el análisis.
    """

    def __init__(self, text: str):
        if not text.strip():
            raise ValueError("El texto está vacío.")

        self.original_text = text
        self.normalized_text = ""
        self.tokens = []
        self.counts = {}
        self.unique_tokens = set()

    def analyze(self):
        """
        Ejecuta el proceso completo de análisis.
        """
        self.normalized_text = normalize_text(self.original_text)
        self.tokens = tokenize(self.normalized_text)

        self.counts = {}
        for token in self.tokens:
            self.counts[token] = self.counts.get(token, 0) + 1

        self.unique_tokens = set(self.tokens)

    def report(self):
        """
        Imprime el reporte completo.
        """

        total_tokens = len(self.tokens)
        unique_count = len(self.unique_tokens)

        print("\n================= REPORTE =================")
        print(f"Total de tokens: {total_tokens}")
        print(f"Tokens únicos: {unique_count}")

        # Top 10 más frecuentes
        print("\nTop 10 tokens más frecuentes:")
        sorted_tokens = sorted(self.counts.items(), key=lambda x: x[1], reverse=True)
        for token, count in sorted_tokens[:10]:
            print(f"{token} -> {count}")

        # Longitud promedio
        if total_tokens > 0:
            avg_length = sum(len(t) for t in self.tokens) / total_tokens
            print(f"\nLongitud promedio de palabra: {avg_length:.2f}")

        # Palabras más largas y cortas
        if self.tokens:
            max_len = max(len(t) for t in self.tokens)
            min_len = min(len(t) for t in self.tokens)

            longest = [t for t in self.unique_tokens if len(t) == max_len]
            shortest = [t for t in self.unique_tokens if len(t) == min_len]

            print(f"\nPalabras más largas ({max_len} caracteres): {longest}")
            print(f"Palabras más cortas ({min_len} caracteres): {shortest}")

        print("===========================================\n")

    def query(self, word: str):
        """
        Consulta frecuencia de una palabra.
        """

        word = word.lower()
        total = len(self.tokens)

        if word not in self.counts:
            print("La palabra no aparece en el texto.")
            return

        freq = self.counts[word]
        percentage = (freq / total) * 100 if total > 0 else 0

        print(f"\nFrecuencia: {freq}")
        print(f"Porcentaje respecto al total: {percentage:.2f}%")

        if freq == 1:
            print("Clasificación: RARA")
        elif freq >= 5:
            print("Clasificación: COMÚN")
        else:
            print("Clasificación: NORMAL")


# ===========================================================
# FUNCIONES DE ENTRADA (I/O)
# ===========================================================

def read_from_file():
    """
    Lee texto desde un archivo .txt con manejo de errores.
    """

    path = input("Ingrese la ruta del archivo .txt: ").strip()

    try:
        if not os.path.exists(path):
            raise FileNotFoundError("Archivo no encontrado.")

        if not path.endswith(".txt"):
            raise ValueError("El archivo debe ser .txt")

        with open(path, "r", encoding="utf-8") as f:
            content = f.read()

        if not content.strip():
            raise ValueError("El archivo está vacío.")

        return content

    except FileNotFoundError as e:
        print(f"Error: {e}")
    except ValueError as e:
        print(f"Error: {e}")
    except OSError:
        print("Error de lectura del archivo.")
    return None


def read_from_console():
    """
    Permite ingresar texto por consola.
    Finaliza con línea END.
    """

    print("Pegue el texto. Escriba END en una línea para terminar:")

    lines = []
    while True:
        line = input()
        if line.strip() == "END":
            break
        lines.append(line)

    content = "\n".join(lines)

    if not content.strip():
        raise ValueError("Texto vacío.")

    return content


# ===========================================================
# PRUEBAS MÍNIMAS (ASSERTS)
# ===========================================================

def run_tests():
    """
    Pruebas mínimas requeridas.
    """

    # Normalización
    assert normalize_text("Hola, Mundo!! Python 3.") == "hola mundo python 3"

    # Tokenización
    assert tokenize("hola mundo") == ["hola", "mundo"]

    # Conteo
    test_text = "hola hola mundo"
    analyzer = TextAnalyzer(test_text)
    analyzer.analyze()

    assert analyzer.counts["hola"] == 2
    assert analyzer.counts["mundo"] == 1

    print("Pruebas mínimas superadas.")


# ===========================================================
# MAIN
# ===========================================================

def main():
    print("Seleccione modo:")
    print("1 - Leer desde archivo")
    print("2 - Ingresar texto por consola")

    option = input("Opción: ").strip()

    text = None

    if option == "1":
        text = read_from_file()
        if text is None:
            return

    elif option == "2":
        try:
            text = read_from_console()
        except ValueError as e:
            print(f"Error: {e}")
            return
    else:
        print("Opción inválida.")
        return

    try:
        analyzer = TextAnalyzer(text)
        analyzer.analyze()
        analyzer.report()

        # Consultas interactivas
        while True:
            word = input("Ingrese palabra para consultar (o 'exit'): ").strip()
            if word.lower() == "exit":
                break
            analyzer.query(word)

    except ValueError as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    run_tests()
    main()