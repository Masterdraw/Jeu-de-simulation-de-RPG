niveau = 5
Nom = input(" Quelle est votre pseudo: ")
enemies = ["Dragon","Squelette","Tyrannoeil","Gobelin"]

defaite = True
print(f" Bonjour {Nom} et bienvenue à notre nouveau jeu Dungeon RPG ")
print("L'objectif vaincre tous les monstres du donjon avec strategie "
      "( pas comme si t'allais les affronter betement mdr )")

while defaite:

    choix = input(" Choisissez votre adversaire (dragon,squelette,tirannoeil,gobelin)" +
                  f" niveau {niveau}: ")

    if choix == "dragon":
        combat = input(" le boutefeu chinois un specimen de niveau 20 le defier ?(oui,non) ")
        print(combat)
        if combat == "oui" and niveau < 20:
            print(" GAME OVER : un petit conseil farmer de l'exp avec d'autres monstres"
                  " pour augmenter votre niveau ")
            continue
        if combat == "oui" and niveau >= 20:
            print(" Excellent vous avez vaincu le dragon et finis le jeu bravo")
            break

        if combat == "non":
            print("Sage decision mon gars")

    if choix == "tyrannoeil":
        combat = input(" Une creature de niveau 15 cauchemardesque qui reigne sur les souterrains"
                       " le defier ?(oui,non) ")
        if combat == "oui" and niveau < 15:
            print(" GAME OVER : un petit conseil farmer de l'exp avec d'autres monstres"
                  " pour augmenter votre niveau ")
            continue
        if combat == "oui" and niveau >= 15:
            print(" Excellent vous avez vaincu le Tyrannoeil vous venez aussi de gagner un bonus"
                  " de 5 barres de niveau")
            niveau += 5
            print(f" Felicitations vous etes monté au niveau {niveau}")

        if combat == "non":
            print(" Sage decision mon gars")

    if choix == "squelette":
        combat = input(" Un mort-vivant de niveau 10 animé d'une magie necronique puissante"
                       " le defier ?(oui,non)")
        if combat == "oui" and niveau < 10:
            print(" GAME OVER : un petit conseil farmer de l'exp avec d'autres monstres"
                  " pour augmenter votre niveau ")
            continue
        if combat == "oui" and niveau >= 10:
            print(" Excellent vous avez vaincu le squelette vous venez aussi de gagner un bonus"
                  " de 2 barres de niveau")
            niveau += 2
            print(f" Felicitations vous etes monté au niveau {niveau}")
        if combat == "non":
            print(" Sage decision mon gars ")

    if choix == "gobelin":
        combat = input(" Une creature de niveau 5 chetive,agile et feroce au caractere cruel"
                       " le defier ?(oui,non) ")
        if combat == "oui":
            print(" Excellent vous avez vaincu le gobelin vous venez aussi de gagner un bonus"
                  " de 1 barres de niveau")
            niveau += 1
            print(f" Felicitations vous etes monté au niveau {niveau}")
        if combat == "non":
            print(" Ah bon !? ok alors ")



