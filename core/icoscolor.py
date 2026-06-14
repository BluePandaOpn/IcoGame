# core/icoscolor.py

class ColorEngine:
    """
    Motor de paleta de colores profesional.
    Permite generar sombras, luces, bordes y complementos 
    partiendo de un color base (RGB).
    """
    base_r = 0
    base_g = 0
    base_b = 0

    @classmethod
    def set(cls, r, g, b):
        """Establece el color base global para el motor de colores."""
        cls.base_r, cls.base_g, cls.base_b = r, g, b
        print(f"[ColorEngine] Color base establecido a: ({r}, {g}, {b})")

    def _ajustar(self, r, g, b, factor):
        """Aplica un factor de brillo y asegura que los valores estén entre 0 y 255."""
        return (
            max(0, min(255, int(r * factor))),
            max(0, min(255, int(g * factor))),
            max(0, min(255, int(b * factor)))
        )

    # --- Grados de Tonalidad ---
    def grado1(self, r, g, b): 
        """Brillo intenso (Luz/Highlight)"""
        return self._ajustar(r, g, b, 1.4)

    def grado2(self, r, g, b): 
        """Color Base (Original)"""
        return (r, g, b)

    def grado3(self, r, g, b): 
        """Sombra suave"""
        return self._ajustar(r, g, b, 0.7)

    def grado4(self, r, g, b): 
        """Sombra profunda (Profundidad)"""
        return self._ajustar(r, g, b, 0.4)

    # --- Funciones de Utilidad ---
    def borde(self, r, g, b):
        """Genera un tono muy oscuro ideal para contornos."""
        return self._ajustar(r, g, b, 0.2)

    def complementario(self, r, g, b):
        """Genera el color matemáticamente opuesto (invierte el espectro)."""
        return (255 - r, 255 - g, 255 - b)

# Instanciamos el motor para usarlo directamente como: from core.icoscolor import icoscolor
icoscolor = ColorEngine()