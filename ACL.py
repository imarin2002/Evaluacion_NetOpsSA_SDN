acl = input("Ingrese numero de ACL: ")

if not acl.isdigit():
    print("INGRESE UN NUMERO!")
else:
    acl = int(acl)

    if (1 <= acl <= 99) or (1300 <= acl <= 1999):
        print("ACL estandar")
    elif (100 <= acl <= 199) or (2000 <= acl <= 2699):
        print("ACL extendida")
    else:
        print("Numero de ACL invalido")