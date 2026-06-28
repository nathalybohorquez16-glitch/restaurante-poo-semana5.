from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


# Crear restaurante
restaurante = Restaurante("Sabores del Ecuador")

# Crear productos
producto1 = Producto(
    nombre="Hamburguesa",
    precio=5.50,
    cantidad=20,
    disponible=True
)

producto2 = Producto(
    nombre="Jugo Natural",
    precio=2.25,
    cantidad=15,
    disponible=True
)

# Crear clientes
cliente1 = Cliente(
    nombre="Daniela Gomez",
    edad=21,
    correo="daniela@gmail.com",
    miembro_vip=True
)

cliente2 = Cliente(
    nombre="Carlos Perez",
    edad=25,
    correo="carlos@gmail.com",
    miembro_vip=False
)

# Agregar productos al restaurante
restaurante.agregar_producto(producto1)
restaurante.agregar_producto(producto2)

# Agregar clientes al restaurante
restaurante.agregar_cliente(cliente1)
restaurante.agregar_cliente(cliente2)

# Mostrar información registrada
print("===================================")
print(" SISTEMA DE GESTIÓN DE RESTAURANTE ")
print("===================================")

print(f"\nRestaurante: {restaurante.nombre}")

restaurante.mostrar_productos()
restaurante.mostrar_clientes()
