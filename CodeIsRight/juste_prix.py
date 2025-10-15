"""Ce script permet de creer un jeu du juste prix"""

__author__ = "hanine_s"

import random


def juste_prix(essai_max):
    """On cree la fonction du jeu."""
    print("\033[1;35mSalam le reuf, bienvenue au Juste Prix !\033[0m")
    print(
        "\033[1;34mJ'ai choisi un nombre entre 1 et 100. "
        "Essaye de le deviner\033[0m"
    )

    nombre_a_trouver = random.randint(1, 100)
    essai = 0

    while essai < essai_max:
        try:
            prompt = (
                f"\033[1;33mTentatives {essai + 1}/{essai_max} \n"
                "Entre ta proposition :\033[0m"
            )
            proposition = int(input(prompt))
        except ValueError:
            print("\033[1;31mErreur : Entre un nombre entier.\033[0m")
            continue

        essai += 1

        if proposition < 1 or proposition > 100:
            print(
                "\033[1;31mErreur : le nombre doit être compris "
                "entre 1 et 100.\033[0m"
            )
            continue

        if proposition < nombre_a_trouver:
            print("\033[1;31mC'est PLUS !\033[0m")
        elif proposition > nombre_a_trouver:
            print("\033[1;31mC'est MOINS !\033[0m")
        else:
            print("\033[1;32mC'est gagné !\033[0m")
            break
    else:
        print(
            f"\033[1;35mTu as perdu, {essai}/{essai_max} "
            "tentatives utilisées.\033[0m"
        )

    rejouer = input("\033[1;34mOn rejoue ? (oui/non) : \033[0m").strip().lower()
    if rejouer == "oui":
        juste_prix(essai_max)
    else:
        print(
            "\033[1;91mH\033[1;92ma\033[1;93ms\033[1;94mt\033[1;95ma "
            "\033[1;96ml\033[1;97ma "
            "\033[1;91mv\033[1;92mi\033[1;93ms\033[1;94mt"
            "\033[1;95ma\033[0m !"
        )


if __name__ == "__main__":
    try:
        choix = input(
            "\033[1;34mTu veux tester le mode difficile ? (oui/non) : \033[0m"
        ).strip().lower()
        if choix == "oui":
            juste_prix(5)
        else:
            juste_prix(10)
    except KeyboardInterrupt:
        print(
            "\n"
            "\033[1;91mH\033[1;92ma\033[1;93ms\033[1;94mt\033[1;95ma "
            "\033[1;96ml\033[1;97ma "
            "\033[1;91mv\033[1;92mi\033[1;93ms\033[1;94mt"
            "\033[1;95ma\033[0m !"
        )
