import conexionRedis

#connetion redis
r = conexionRedis.r

# HSET - Crear un hash "usuario:1"
r.hset("usuario:1", mapping={
    "nombre": "José",
    "edad": 20,
    "ciudad": "Bogotá"
})

# HGETALL - Obtener todos los campos
usuario = r.hgetall("usuario:1")

# Decodificar valores de bytes a str
usuario_decodificado = {k.decode(): v.decode() for k, v in usuario.items()}
print("Usuario:", usuario_decodificado)
