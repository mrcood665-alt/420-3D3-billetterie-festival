"""""
Story 1 — Le programme du festival
Le festival se déroule sur 3 jours (vendredi, samedi, dimanche). Chaque journée comporte plusieurs spectacles sur différentes scènes. L'application de départ affiche le programme sous forme de dictionnaires Python. Votre première tâche est de modéliser ce programme avec de vraies classes.

Critères d'acceptation :

 Il existe une classe Spectacle avec au minimum les attributs : nom, scene, heure, categorie, places (nombre de places disponibles), prix_base, statut (ex. : "disponible", "complet" - initialisé par défaut à "disponible").
 Il existe une classe Journee avec un attribut nom (ex. : "Vendredi") et une liste de spectacles
 Il existe une classe Festival avec un attribut nom et une liste de journées
 La page d'accueil affiche le programme en utilisant ces objets (pas des dictionnaires)
 Spectacle.__repr__() retourne une chaîne lisible (ex. : Spectacle('Les Étoiles du Nord', vendredi 20h00))
 Spectacle.__eq__() compare deux spectacles par leur nom et leur heure
Contraintes techniques :

Le frontend de la story 1 est fourni — vous n'avez qu'à passer les bons objets à render_template()
Tests manuels :

 Lancer l'application et visiter / — le programme s'affiche correctement
 Dans le terminal Python, créer deux spectacles identiques et vérifier que s1 == s2 retourne True
"""

FESTIVAL = {
    "nom": "Festival Montréal en Fête",
    "journees": [
        {
            "nom": "Vendredi",
            "spectacles": [
                {"nom": "Les Étoiles du Nord",  "scene": "Grande Scène",   "heure": "19h00", "categorie": "pop",      "places": 5, "prix_base": 45.0, "statut": "disponible"},
                {"nom": "DJ Soleil",             "scene": "Grande Scène",   "heure": "22h00", "categorie": "électro",  "places": 5, "prix_base": 40.0, "statut": "disponible"},
                {"nom": "Trio Harmonie",         "scene": "Scène Jazz",     "heure": "18h00", "categorie": "jazz",     "places": 3, "prix_base": 35.0, "statut": "disponible"},
            ]
        },
        {
            "nom": "Samedi",
            "spectacles": [
                {"nom": "Voix du Fleuve",        "scene": "Grande Scène",   "heure": "20h00", "categorie": "folk",     "places": 5, "prix_base": 50.0, "statut": "disponible"},
                {"nom": "Quatuor Montréal",      "scene": "Scène Classique","heure": "17h00", "categorie": "classique","places": 4, "prix_base": 55.0, "statut": "disponible"},
                {"nom": "Rythmes du Monde",      "scene": "Scène Jazz",     "heure": "21h00", "categorie": "world",    "places": 3, "prix_base": 38.0, "statut": "disponible"},
            ]
        },
        {
            "nom": "Dimanche",
            "spectacles": [
                {"nom": "Grand Finale",          "scene": "Grande Scène",   "heure": "21h00", "categorie": "pop",      "places": 5, "prix_base": 60.0, "statut": "disponible"},
                {"nom": "Jazz Fusion Session",   "scene": "Scène Jazz",     "heure": "16h00", "categorie": "jazz",     "places": 3, "prix_base": 35.0, "statut": "disponible"},
                {"nom": "Acoustic Corner",       "scene": "Scène Émergence","heure": "14h00", "categorie": "folk",     "places": 2, "prix_base": 25.0, "statut": "disponible"},
            ]
        },
    ]
}




class Spectacle:
    def __init__(self, nom:str, scene:str, heure:int, categorie:str, places:int, prix_base:float):
        self.nom = nom
        self.scene = scene
        self.heure = heure
        self.categorie = categorie
        self.places = places
        self.prix_base = prix_base
        self.statut = "disponible"

    def __repr__(self):
        return f"Nom: {self.nom}, Scene: {self.scene}, Heure: {self.heure}, categorie: {self.categorie}, places: {self.places}, prix_base: {self.prix_base}, statut: {self.statut}"

    def __eq__(self, value):
     if not isinstance(value, Spectacle):
        return NotImplemented

     return self.nom == value.nom and self.heure == value.heure



class Journee:
    def __init__(self, nom:str, spectacles:list):
        self.nom = nom
        self.spectacles = spectacles


class Festival:
    def __init__(self, nom:str, liste_journee:list):
        self.nom = nom
        self.liste_journee = liste_journee