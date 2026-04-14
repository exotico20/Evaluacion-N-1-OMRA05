acl = int(input("Introduce el número de ACL IPv4: "))

if (acl >= 1 and acl <= 99) or (acl >= 1300 and acl <= 1999):
    print("El número introducido corresponde a una ACL IPV4 ESTANDAR")
elif (acl >= 100 and acl <= 199) or (acl >= 2000 and acl <= 2699):
    print("El número introducido corresponde a una ACL IPV4 EXTENDIDA")
else:
    print("El número no corresponde a una lista de acceso")
