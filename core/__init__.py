# core/__init__.py

# Importamos los sub-módulos para que estén disponibles como core.nombre
from . import anima
from . import pixel
from . import icoscolor
from . import canvas
from . import esencial
from . import render

# Mantenemos shorthands para instancias globales específicas si se desea
from .pixel import pixel
from .icoscolor import icoscolor
