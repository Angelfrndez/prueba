# 1.
import math
print(math.sqrt(81))
print(math.cos(0))
print(math.floor(3.9))
print(math.exp(2))

# 2.
print("python".upper())
print(" hola ".strip())
print("Hola mundo".replace("mundo","Python"))  
print("manzana".count("a"))

# 3.
import datetime
print(datetime.date.today())
print(datetime.datetime.now().time())
fecha = datetime.date(2025, 1, 1)
print(fecha.strftime("%A"))
print(datetime.date.today().strftime("%d/%m/%Y"))

# 4.
print(hex(255))  
print(f"{3.14159:.2f}")  
print(int("123"))  
print(bin(7))  

# 5.
import os
print(os.getcwd())  
print(os.path.join("/home/user","documento.txt"))  
print(os.path.splitext("informe.pdf"))  

# 6.
import random
print(random.random())
print(random.randint(1,10))

# 7.
import statistics
print(statistics.mean([10,20,30]))  
print(statistics.median([2,8,5]))  

# 8.
import calendar
print(calendar.month(2025,9))  
print(calendar.firstweekday())  

# 9.
print(format(1000,".2e"))  
print(abs(-42))  

# 10.
import platform
print(platform.system())  
print(platform.python_version())  
