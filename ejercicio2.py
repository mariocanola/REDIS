import conexionRedis

#connetion redis
r = conexionRedis.r 

# LPUSH - Agregar elementos (se insertan al inicio)
r.lpush("tareas", "dormir", "comer", "estudiar")

# LRANGE - Obtener lista completa
tareas = r.lrange("tareas", 0, -1)
tareas_decodificadas = [t.decode() for t in tareas]
print("Lista de tareas:", tareas_decodificadas)
