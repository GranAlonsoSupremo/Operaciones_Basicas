salariobruto = float(input("salario bruto: "))
porcentaje = float(input(" % Impuestos:" ))
deducciones = float(input("Deducciones : "))
impuesto = salariobruto * (porcentaje / 100)
salarioneto = salariobruto - impuesto - deducciones
print("Salario Neto:", salarioneto)