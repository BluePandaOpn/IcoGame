# core/esencial.py

class Objet:
    """Representa una figura completa (objeto) en lugar de píxeles aislados."""
    def __init__(self, name="Figura"):
        self.name = name
        self.vertices = []  # Lista de puntos que componen la figura
        self.position = [0, 0]

    def set_vertices(self, matrix):
        """Convierte una matriz en un conjunto de puntos de objeto."""
        self.vertices = matrix # Ahora el objeto conoce su forma actual

class Export:
    def __init__(self, scope="private"):
        self.scope = scope  # "private" o "public"
        self.registry = []  # Lista para guardar las capas registradas
        self.active_objects = []

    def register(self, layer_data):
        """Registra una capa para ser exportada o animada"""
        self.registry.append(layer_data)

    def register_object(self, obj):
        """Registra un objeto completo en el sistema de exportación."""
        self.active_objects.append(obj)

    def is_private(self):
        return self.scope == "private"

# Definimos los tipos de exportación para usar en tu código
private = "private"
public = "public"