# core/canvas.py

# Almacena el estado actual del fotograma (configuración + matriz)
_frame_data = {
    "matrix": [],
    "config": {}
}

def set_config(key, value):
    """
    Permite que otros módulos (como pixel.py) guarden configuraciones
    globales para el fotograma actual.
    """
    _frame_data["config"][key] = value

def draw(*matrix):
    """
    Captura la matriz de píxeles y la combina con la configuración previa.
    Retorna el paquete completo listo para ser procesado por el motor de render.
    """
    _frame_data["matrix"] = matrix
    # Creamos una copia del estado actual (matriz y una copia del dict de config)
    snapshot = {
        "matrix": _frame_data["matrix"],
        "config": _frame_data["config"].copy()
    }
    # Limpiamos los datos globales para que la siguiente capa empiece de cero
    clear()
    return snapshot

def clear():
    """Limpia los datos después de cada renderizado para el siguiente fotograma"""
    _frame_data["matrix"] = []
    _frame_data["config"] = {}