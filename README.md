# 🎨 icogame - Procedural Icon Engine for Pygame

!Python Version
!Pygame-ce
!License
!Status

**icogame** es una librería ligera y modular diseñada para desarrolladores de Pygame que quieren control total sobre su interfaz visual. Olvídate de gestionar cientos de archivos `.png` o `.ico`. Con **icogame**, tus iconos son **procedurales**: se definen mediante matrices de datos y se renderizan en tiempo real.

> "Diseñado para creadores que prefieren el código sobre los editores de imagen."

## ✨ Características

*   🖌️ **Matrices de Píxeles:** Dibuja tus iconos usando estructuras de datos puras de Python.
*   📐 **Escalado Inteligente:** Ajusta el tamaño de tus iconos (`pixel_scale`) sin distorsión, manteniendo un pixel-art perfecto.
*   🎨 **IcosColor Engine:** Un motor de color avanzado que genera sombras, luces y bordes automáticamente a partir de un color base.
*   🎞️ **State-of-the-art Animation:** Sistema de capas dinámicas con control de FPS independiente del ciclo de juego.
*   🧩 **Componentes Desacoplados:** Una arquitectura limpia donde el renderizado, la lógica y los activos viven en armonía.

---

## 🏗️ Anatomía del Proyecto

El corazón de la librería se divide en dos grandes bloques:

```text
icogame/
├── core/                # ⚙️ El Motor (The Engine)
│   ├── anima.py         # Lógica de capas y tiempos
│   ├── canvas.py        # Almacén de estados de dibujo
│   ├── icoscolor.py     # Generador de sombras y luces
│   ├── pixel.py         # Configuración de escala
│   └── render.py        # El dibujante (Pixel Pusher)
└── icos/                # 📦 El Set de Iconos (The Assets)
    ├── home.py          # Icono de Casa
    ├── trophy.py        # Icono de Trofeo animado
    ├── Settings.py      # Icono de Engranaje
    └── x.py             # Icono de Cierre
```

---

## 🚀 Guía de Inicio Rápido

Integrar un icono en tu juego toma menos de 10 líneas de código:

```python
import pygame
from icogame import core, icos

def main():
    pygame.init()
    screen = pygame.display.set_mode((800, 600))
    
    # 1. El exportador gestiona la sesión de dibujo
    export = core.esencial.Export()
    
    # 2. Definimos nuestro objeto en el mundo
    obj_home = core.esencial.Objet(name="Home")
    obj_home.position = [400, 300]
    
    # 3. Extraemos el 'snapshot' del icono
    casa_data = icos.Casa(export).data

    while True:
        screen.fill((30, 30, 35))
        core.render.render(screen, casa_data, obj_home.position)
        pygame.display.flip()
```

---

## 👩‍🎨 SDK de Desarrollo: Crea tu propio Icono

Crear un nuevo icono es súper fácil. Solo tienes que crear un archivo en `icogame/icos/` (por ejemplo `save.py`):

```python
from .. import core

def SaveIcon(export):
    core.anima.Anima.name("Save")
    
    # Configuración del lienzo (16x16 es el estándar)
    core.pixel.canvas.size(16, 16)
    core.pixel.size(1, 1) # Escala
    
    # Definir paleta de colores
    core.canvas.set_config('colors', {
        1: (0, 120, 215), # Azul principal
        2: (255, 255, 255) # Blanco
    })

    # Dibujar matriz (0=transparente)
    matrix = [
        [1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0],
        [1,2,2,2,2,2,2,2,2,2,2,2,1,1,1,0],
        [1,2,1,1,1,1,1,1,1,1,1,2,1,1,1,1],
        [1,2,1,1,1,1,1,1,1,1,1,2,1,1,1,1],
        # ... continuar el dibujo ...
    ]
    
    data = core.canvas.draw(*matrix)
    return core.anima.Layer(data)
```

Luego, regístralo en `icogame/icos/__init__.py`:
```python
from .save import SaveIcon
```

---

## 🖱️ Interactividad

Puedes detectar colisiones fácilmente con la posición de los objetos:

```python
if event.type == pygame.MOUSEBUTTONDOWN:
    mx, my = event.pos
    ox, oy = obj_home.position
    if ox <= mx <= ox + 16 and oy <= my <= oy + 16:
        print("¡Clic en la casa!")
```

---

## 📜 Licencia

Este proyecto es de código abierto. ¡Siéntete libre de añadir más iconos al set!