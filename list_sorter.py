# Programme qui permet de remettre les éléments d'une liste dans l'ordre
# Il compte le nombre de coups nécéssaire pour terminer la remise en ordre
# La fonction compare les éléments de la liste échange de place l'élément 
# de la liste adjacente jusqu'à ce que la liste soit entièrement triée dans l’ordre croissant.
# Une variable sert à stocker le nombre de coups nécéssaires à l'opération
# La boucle principale se répète autant de fois qu'il y a de valeurs dans la liste
# La boucle secondaire se répéte autant de fois qu'il reste d'éléments à déplacer
# Si la valeur de l'index suivant est supérieur à l'index précédent alors on échange les deux valeurs
#
# Variables:
#   liste_désordonnée/list_to_sort : liste/list = [25,22,12,90,34,64,11]
#   liste/L : liste/list
#   nombre_de_coups/repetition : entier/int
#   
# Pseudocode:
#   Début
#       liste_désordonnée = [25,22,12,90,34,64,11]
#       Fonction mets_dans_l_ordre(liste)
#           nombre_de_coups = 0
#           Pour i allant de 0 à longueur de liste - 1
#               Pour j allant de 0 à longueur de liste - 1 - i
#                   Si liste[j] > liste[j+1]:
#                       liste[j], liste[j+1] = liste[j+1], liste[j]
#                       nombre_de_coups = nombre_de_coups + 1
#                   FinSi
#               FinPour
#           FinPour
#           Affiche "Nombre total de coups nécéssaires pour trier la liste: {repetition}"
#           Affiche "Liste triée: {liste}"
#       FinFonction
#       mets_dans_l_ordre(liste_desordonnée)
#   Fin

list_to_sort = [25,22,12,90,34,64,11]
def my_sort(L):
    repetition = 0
    for i in range(0,len(L)-1):
        for j in range(0,len(L)-1-i):
            if L[j] > L[j+1]:
                L[j], L[j+1] = L[j+1], L[j]
                repetition += 1
    print(f"Nombre total de coups nécéssaires pour trier la liste: {repetition}")
    print(f"Liste triée: {L}")
my_sort(list_to_sort)