# core/anima.py

class Layer:
    """Representa una capa individual."""
    def __init__(self, data):
        self.data = data

    def __add__(self, other):
        if isinstance(other, Layer):
            return [self, other]
        elif isinstance(other, list):
            return [self] + other
        return [self, other]

class Anima: # <--- Cambiado de 'anima' a 'Anima'
    """Clase principal para gestionar la animación."""
    _current_name = "Default"
    _global_speed = 5 # Representa el delay entre frames (ticks)

    def __init__(self, frames):
        self.frames = frames if isinstance(frames, list) else [frames]
        self.current_index = 0
        self.timer = 0
        self.speed = Anima._global_speed 

    @staticmethod
    def fps(value):
        """Define el tiempo en segundos que dura cada frame antes de cambiar."""
        # Multiplicamos los segundos por 60 (la base de FPS en main.py)
        Anima._global_speed = int(value * 60)

    @staticmethod
    def name(n):
        """Define el nombre de la animación globalmente."""
        Anima._current_name = n # Cambiado a 'Anima'

    @staticmethod
    def init():
        """Inicializa la animación."""
        print(f"[Anima] Iniciando animación: {Anima._current_name}")

    def get_frame(self):
        """Retorna la matriz del frame actual y avanza el ciclo."""
        frame = self.frames[self.current_index].data
        
        self.timer += 1
        if self.timer >= self.speed:
            self.timer = 0
            self.current_index = (self.current_index + 1) % len(self.frames)
            
        return frame