import redis 

r = redis.Redis(host='localhost', port=6379, db=0)

if r.ping():
    print("Conexión exitosa a Redis")