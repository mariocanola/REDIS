# ==============================
# CRUD de Productos con Redis
# ==============================
import conexionRedis

r =  conexionRedis.r


def crear_producto(id, nombre, precio):
    r.hset(f"producto:{id}", mapping={"nombre": nombre, "precio": precio})
    print(f"✅ Producto {nombre} creado")

def leer_producto(id):
    datos = r.hgetall(f"producto:{id}")
    if not datos:
        print("❌ Producto no encontrado")
        return
    print({k.decode(): v.decode() for k, v in datos.items()})

def actualizar_producto(id, campo, nuevo_valor):
    if r.exists(f"producto:{id}"):
        r.hset(f"producto:{id}", campo, nuevo_valor)
        print(f"🔄 Producto {id} actualizado")
    else:
        print("❌ Producto no encontrado")

def eliminar_producto(id):
    r.delete(f"producto:{id}")
    print(f"🗑️ Producto {id} eliminado")

# Pruebas
crear_producto(1, "Galletas", "5000")
leer_producto(1)
actualizar_producto(1, "precio", "5500")
leer_producto(1)
eliminar_producto(1)
leer_producto(1)
