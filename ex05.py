def lire_nombre(invite):
    valeur = input(invite)
    try:
        return int(valeur)
    except ValueError:
        return float(valeur)


a = lire_nombre("Premier nombre : ")
b = lire_nombre("Deuxième nombre : ")
c = lire_nombre("Troisième nombre : ")

mediane = sorted([a, b, c])[1]

print("Médiane des trois nombres :")
print(mediane)
