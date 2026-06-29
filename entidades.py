class Usuario:
    def __init__(self, nombre, correo,coord_x, coord_y):
        self.nombre = nombre
        self.correo = correo
        self.ubicacion = (coord_x, coord_y)

class Comercio:
    def __init__(self, nombre, correo, coord_x, coord_y):
        self.nombre = nombre
        self.correo = correo
        self.ubicacion = (coord_x, coord_y)
        
class Repartidor:
    def __init__(self, nombre, correo, coord_x, coord_y):
        self.nombre = nombre
        self.correo = correo
        self.ubicacion = (coord_x, coord_y)
        self.disponible = True

    def __str__(self):
        estado = "🟢 Libre" if self.disponible else "🔴 Ocupado"
        return f"Repartidor: {self.nombre} | {estado} | Posición: {self.ubicacion}"