n=int(input("Entrer le nombre minimum (plus grand que 1). n= "))
m=int(input("Entrer le nombre maximaum (strictement positif). m= "))
premier=True
nb_premier = 0
somme_premiers = 0
liste_premiers = []
liste_premiers_jumaux = []

while n<=1 or m<n:
    print("Erreur! Veuillez choisir des entiers valides.")
    n=int(input("Entrer le nombre minimum (strictement positif). n= "))
    m=int(input("Entrer le nombre maximaum (strictement positif). m= "))

for i in range(n, m+1) :
    for j in range(2, int(i**0.5)+1) :
        if i%j==0 :
            print(i, " = ", j, " * ", i//j)
            premier=False
    if premier :
        print(i, " est un nombre premier")
        nb_premier += 1
        somme_premiers = somme_premiers + i
        liste_premiers.append(i)
    else :
        premier=True
            
print("Il y a ", nb_premier, " nombres premiers entre ", n, " et ", m, ".")
print("La somme de tous les nombres premiers entre ", n, " et ", m, " est: somme = ", somme_premiers)

if nb_premier>1:
    plus_petit_premier = liste_premiers[0]
    plus_grand_premier = liste_premiers[nb_premier-1]
    print("Le plus petit nombre premier entre ", n, " et ", m, " est ", plus_petit_premier)
    print("Le plus grand nombre premier entre ", n, " et ", m, " est ", plus_grand_premier)
    for k in range(len(liste_premiers)-1):
        prem = liste_premiers[k]
        prochain_prem = liste_premiers[k+1]
        if (prochain_prem - prem) == 2:
            liste_premiers_jumaux.append((prem, prochain_prem))
    print("La liste de tous les premiers jumaux entre ", n, " et ", m, " est ", liste_premiers_jumaux)

elif nb_premier==1:
    print("Il n'y a qu'un seul nombre premier entre ", n, " et ", m, " donc c'est le plus petit et le plus grand en meme temps.")
    print("Il n'y a qu'un seul nombre premier entre ", n, " et ", m, " donc il n'y a pas de nombres premiers jumaux.")
else:
    print("Il n'y a aucun nombre premier entre ", n, " et ", m, " donc il n'y a pas de plus petit ou plus grand premier.")
    print("Il n'y a aucun nombre premier entre ", n, " et ", m, " donc il n'y a pas de nombres premiers jumaux.")


