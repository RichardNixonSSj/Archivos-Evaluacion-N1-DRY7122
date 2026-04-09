numero_acl = int(input("Introduce el número de ACL IPv4: "))

if (numero_acl >= 1 and numero_acl <= 99) or (numero_acl >= 1300 and numero_acl <= 1999):
    print("El número corresponde a una ACL Estándar.")
elif (numero_acl >= 100 and numero_acl <= 199) or (numero_acl >= 2000 and numero_acl <= 2699):
    print("El número corresponde a una ACL Extendida.")
else:
    print("El número no corresponde a una lista de acceso.")
