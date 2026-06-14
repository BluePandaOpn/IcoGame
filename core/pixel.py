# core/pixel.py
from .canvas import set_config

class CanvasConfig:
    """Clase para manejar la configuración del lienzo"""
    def size(self, w, h):
        set_config('canvas_size', (w, h))

class PixelEngine:
    """Motor para gestionar dimensiones y configuraciones de píxeles"""
    def __init__(self):
        # Esto habilita la sintaxis: pixel.canvas.size()
        self.canvas = CanvasConfig()

    def size(self, w, h):
        """Define el tamaño de cada píxel (escala)"""
        set_config('pixel_scale', (w, h))

    def color(self, **kwargs):
        """
        Define los colores. 
        Uso: pixel.color(red=1, green=2, blue=3)
        Guarda los valores en el config para usarlos en el render
        """
        set_config('colors', kwargs)

# Creamos la instancia para que al hacer 'from core.pixel import pixel'
# tengas el objeto listo para usar.
pixel = PixelEngine()