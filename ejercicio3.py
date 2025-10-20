import conexionRedis

#connetion redis
r = conexionRedis.r

# SADD - Agregar elementos (los duplicados no se guardan)
r.sadd("amigos", "Ana", "Luis", "Ana")

# SMEMBERS - Mostrar miembros
amigos = r.smembers("amigos")
amigos_decodificados = [a.decode() for a in amigos]
print("Amigos:", amigos_decodificados)

# SISMEMBER - Verificar si "Luis" está en el conjunto
existe = r.sismember("amigos", "Luis")
print("¿Luis está en el conjunto?", existe)
