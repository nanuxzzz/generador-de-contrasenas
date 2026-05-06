import random
caracteres="+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
contrasena=int(input('que longitud de contrasena deseas? '))
congenerada=''
for i in range(contrasena):
    congenerada=congenerada+random.choice(caracteres)
print(congenerada)
