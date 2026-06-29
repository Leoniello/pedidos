class Pedido:    
    def __init__(self, usuario, comercio, descripcion):
        self.usuario = usuario
        self.comercio = comercio
        self.descripcion = descripcion
        self.repartidor = None
        self.estado = "Pendiente"
    
    def avanzar_estado (self, nuevo_estado):
        self.estado = nuevo_estado
        print(f"📦 El pedido de {self.descripcion} ahora está: {self.estado}")

    def asignar_repartidor(self, repartidor):
        self.repartidor = repartidor
        repartidor.disponible = False
        self.estado = "En camino"
        print(f"🛵 ¡{repartidor.nombre} va a buscar tu pedido al comercio {self.comercio.nombre}!")