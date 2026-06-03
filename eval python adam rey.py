import random

class Personnage:
    def __init__(self, nom):
        self.nom = nom
        self.attaque = random.randint(5, 20)
        self.points_de_vie = random.randint(50, 100)
        self.potions = 3
    
    def attaquer(self, cible):
        degats = random.randint(1, self.attaque)
        cible.points_de_vie -= degats
        print(f"{self.nom} attaque {cible.nom} et lui inflige {degats} points de dégâts!")
    
    def get_etat_personnage(self):
        return f"{self.nom}: {self.points_de_vie} pv, {self.attaque} att, {self.potions} potions restantes"
    
    def utiliser_popo(self):
        if self.potions > 0:
            soin = 15 + random.randint(5, 10)
            self.points_de_vie += soin
            self.potions -= 1
            print(f"{self.nom} utilise une potion et récupère {soin} points de vie! ({self.potions} potions restantes)")
        else:
            print(f"{self.nom} n'a plus de potions!")

perso1 = Personnage("Hugo")
perso2 = Personnage("Maxence")

print(perso1.get_etat_personnage())
print(perso2.get_etat_personnage())

tour = random.choice([perso1, perso2])


while perso1.points_de_vie > 0 and perso2.points_de_vie > 0:
    adversaire = perso2 if tour == perso1 else perso1
    tour.attaquer(adversaire)
    
    if adversaire.points_de_vie > 0:
        adversaire.attaquer(tour)
    
    print(perso1.get_etat_personnage())
    print(perso2.get_etat_personnage())
    
    if tour.potions > 0 and tour.points_de_vie < 30:
        tour.utiliser_popo()
    if adversaire.potions > 0 and adversaire.points_de_vie < 30:
        adversaire.utiliser_popo()
    
    tour = adversaire
#qui est vaincu et qui rempote le combat
if perso1.points_de_vie <= 0:
    print(f"{perso1.nom} est vaincu! {perso2.nom} remporte le combat!")
elif perso2.points_de_vie <= 0:
    print(f"{perso2.nom} est vaincu! {perso1.nom} remporte le combat!")
