"""Ce script permet de creer un jeu du juste prix"""

__author__ = "hanine_s"


import random


def juste_prix():
    """On creer la fonction du jeu"""
    print("Salam le reuf, bienvenue au Juste Prix !")
    print("J'ai choisi un nombre entre 1 et 100. Essaye de le deviner")

    nombre_a_trouver = random.randint(1, 100)
    essai = 0
    essai_max = 10

    while essai < essai_max:
        try:
            proposition = int(input(f"Tentatives {essai +1}/10 \nEntre ta propositition :"))
        except ValueError:
            print("Erreur : Entre un nombre entier.")
            continue

        essai += 1

        if proposition < 1 or proposition > 100:
            print("Erreur : le nombre doit être compris entre 1 et 100.")
            continue


        if proposition < nombre_a_trouver:
            print("PLUS")
        elif proposition > nombre_a_trouver:
            print("MOINS")
        else:
            print(f"Le nombre est correct !")
            break

    else:
        print("Perdu ! Vous n'avez plus de tentatives...")

    rejouer = input("Voulez-vous rejouer ? (oui/non) : ").strip().lower()
    if rejouer == "oui":
        juste_prix()
    else:
        print("Merci d'avoir joué ! À bientôt.")


if __name__ == "__main__":
    try:
        juste_prix()
    except KeyboardInterrupt:
        print(f"\nProgramme interrompu.")
