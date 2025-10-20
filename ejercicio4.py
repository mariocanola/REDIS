import conexionRedis

#connetion redis
r = conexionRedis.r

# ZADD - Agregar miembros con sus puntuaciones
r.zadd("ranking", {"Ana": 100, "Luis": 200, "Carlos": 150})

# ZREVRANGE - Obtener del mayor al menor
ranking = r.zrevrange("ranking", 0, -1, withscores=True)
ranking_decodificado = [(n.decode(), int(p)) for n, p in ranking]
print("Ranking:", ranking_decodificado)
