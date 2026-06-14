# core/render.py
import pygame

def render(screen, frame_data, pos=(0, 0)):
    """
    Toma los datos del frame actual y los dibuja en la pantalla.
    
    frame_data debe contener:
    - 'matrix': La lista de listas con los números.
    - 'config': Diccionario con 'size', 'pixel_size', 'colors', etc.
    """
    
    matrix = frame_data.get('matrix', [])
    config = frame_data.get('config', {})
    
    if not matrix:
        return

    # Extraer configuración
    # Si no hay configuración definida, usamos valores por defecto
    rows = len(matrix)
    cols = len(matrix[0])
    
    # Calculamos el área de dibujo (podemos usar el tamaño de pantalla o del config)
    pixel_scale = config.get('pixel_scale')
    if pixel_scale:
        cell_w, cell_h = pixel_scale
    else:
        screen_w, screen_h = screen.get_size()
        cell_w = screen_w // cols
        cell_h = screen_h // rows

    # Extraemos el diccionario de colores (ej: {1: (255, 0, 0), 2: (0, 255, 0)})
    color_map = config.get('colors', {})
    offset_x, offset_y = pos

    # Bucle de dibujo
    for r, row in enumerate(matrix):
        for c, val in enumerate(row):
            # Si el valor es 0, es transparente (no dibujamos)
            if val != 0:
                # Obtenemos color, si no existe en el mapa, usamos blanco por defecto
                color = color_map.get(val, (255, 255, 255))
                
                # Dibujamos el rectángulo
                pygame.draw.rect(
                    screen, 
                    color, 
                    (offset_x + c * cell_w, offset_y + r * cell_h, cell_w, cell_h)
                )

def render_anim(screen, anim_object):
    """
    Método específico para renderizar objetos de animación.
    """
    current_frame = anim_object.get_frame()
    render(screen, current_frame)