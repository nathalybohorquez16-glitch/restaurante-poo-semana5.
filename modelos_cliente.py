class Cliente:
    def __init__(self, nombre: str, edad: int, correo: str, miembro_vip: bool):
        self.nombre = nombre
        self.edad = edad
        self.correo = correo
        self.miembro_vip = miembro_vip

    def __str__(self):
        tipo = "VIP" if self.miembro_vip else "Regular"
        return f"Cliente: {self.nombre} | Edad: {self.edad} | Correo: {self.correo} | Tipo: {tipo}"
