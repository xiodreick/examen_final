palabra="fin"
op=palabra.lower().strip()
while True:
    input("ingrese nombre por favor: ")
    if op== palabra:
        print("palabra correcta, acceso concedido")
        break
    else:
        print("palabra erronea, vuelva a intentar")
