usuario = (input("Escribe tu nombre completo: "))
print("Te damos la bienvenida " + usuario + " ¡Es un gusto tenerte aqui!")

print("Para continuar con la generación de su factura necesitamos que: ")
total = int(input("Escribas el total de tu compra: $"))

if total >= 50000 and total <= 499000:
    print("Su descuento es: -$10000")
elif total <=49000:
    print("Su descuento es: $0")
elif total >= 500000:
    print("Su descuento es: $40000")










