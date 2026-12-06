
import pygame
import random
import math
import sqlite3

pygame.init()

FPS = 60

DUREE_SURVOL = 0.01
TAILLE_CURSEUR = (30, 30)

info = pygame.display.Info()
WIDTH = info.current_w
HEIGHT = info.current_h

screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.FULLSCREEN)
pygame.display.set_caption("Mon jeu")

clock = pygame.time.Clock()

background = pygame.image.load(
    "Projet_terminale//carte.png"
).convert()

background = pygame.transform.scale(background, (WIDTH, HEIGHT))

curseur = pygame.image.load(
    "Projet_terminale//c2.png"
).convert_alpha()

curseur = pygame.transform.scale(curseur, (25,25))

positions = {
    "N'Djamena": (0.50, 0.49),
    "Paris": (0.454, 0.34),
    "Londres": (0.445, 0.318),
    "Pékin": (0.768, 0.368),
    "Los Angeles": (0.113, 0.39),
    "New Delhi": (0.67, 0.43),
    "Moscou": (0.53, 0.317),
    "Tokyo": (0.8365, 0.388),
    "Jakarta": (0.764, 0.59),
    "Rio": (0.315, 0.662),
    "Ushuaia": (0.271, 0.815),
    "Ottawa": (0.245, 0.348),
    "Le Cap": (0.5, 0.718),
    "Téhéran": (0.6, 0.388),
    "Sydney": (0.88, 0.698),
    "Perth": (0.78, 0.695),
    "Le Caire": (0.53, 0.435),
    "Dakar": (0.395, 0.486),
    "Lima": (0.21, 0.61),
    "Lisbonne": (0.422, 0.381),
    "Alger": (0.456, 0.397),
    "Dubaï": (0.605, 0.445),
    "Austin": (0.18, 0.413),
    "Séoul": (0.805, 0.396),
    "Anchorage": (0.096, 0.274),
    "New York": (0.235, 0.368),
    "Kampala": (0.54, 0.57),
    "Bangkok": (0.738, 0.491),
    "Hong-Kong": (0.769, 0.45),
    "Singapour": (0.752, 0.552),
    "Bangalore": (0.673, 0.5),
    "Budapest": (0.483, 0.336),
    "Kinshasa": (0.491, 0.57),
    "Asùncion": (0.275, 0.668)
}

curseurs = {}

for ville, position in positions.items():
    x = int(WIDTH * position[0])
    y = int(HEIGHT * position[1])
    curseurs[ville] = curseur.get_rect(center=(x, y))

FOND = (7, 13, 27)
VERT = (0, 210, 185)
BLEU = (0, 125, 190)
BLANC = (220, 240, 245)
GRIS = (115, 145, 165)

petit = pygame.font.SysFont("consolas", int(HEIGHT * 0.018))
mini = pygame.font.SysFont("consolas", int(HEIGHT * 0.012), bold=True)

temps = 0
bouton_retour = pygame.Rect(55, 55, 145, 50)
particules = []

for i in range(65):
    particules.append([
        random.randint(0, WIDTH),
        random.randint(0, HEIGHT),
        random.randint(1, 3),
        random.uniform(0.3, 1.2)
    ])

class Maladie:
    def __init__(self, nom, type_virus, contagiosite):
        self.nom = nom
        self.type_virus = type_virus
        self.contagiosite = contagiosite

class Ville:
    def __init__(self, nom):
        self.nom = nom
        self.pays = "INCONNU"
        self.population = "INCONNU"
        self.superficie = "INCONNU"
        self.__nb_malades = "INCONNU"
        self.__nb_deces = "INCONNU"
        self.image = None

        try:
            connexion = sqlite3.connect("BD_projet.db")
            curseur_db = connexion.cursor()

            curseur_db.execute(
                "SELECT pays, nb_hab, superficie, nb_malades, nb_morts, image FROM ville WHERE nom = ?",
                (nom,)
            )

            donnees = curseur_db.fetchone()
            connexion.close()

            if donnees:
                self.pays = donnees[0] if donnees[0] is not None else "INCONNU"
                self.population = donnees[1] if donnees[1] is not None else "INCONNU"
                self.superficie = donnees[2] if donnees[2] is not None else "INCONNU"
                self.__nb_malades = donnees[3] if donnees[3] is not None else "INCONNU"
                self.__nb_deces = donnees[4] if donnees[4] is not None else "INCONNU"

                if donnees[5]:
                    try:
                        self.image = pygame.image.load(donnees[5]).convert()
                    except (pygame.error, FileNotFoundError):
                        self.image = None

        except sqlite3.Error:
            pass

    def get_nb_malades(self):
        return self.__nb_malades

    def get_nb_deces(self):
        return self.__nb_deces

maladie_actuelle = None

ville_actuelle = None

def dessiner_texte(message, police, couleur, x, y):
    surface = police.render(str(message), True, couleur)
    screen.blit(surface, (int(x), int(y)))

def dessiner_bouton_retour(souris):
    bouton = pygame.Rect(55,25 , 145, 50)

    if bouton.collidepoint(souris):
        couleur = VERT
        couleur_texte = FOND
    else:
        couleur = BLEU
        couleur_texte = BLANC

    pygame.draw.rect(screen, couleur, bouton, border_radius=12, width=2)

    if bouton.collidepoint(souris):
        pygame.draw.rect(
            screen,
            (0, 80, 90),
            bouton.inflate(8, 8),
            border_radius=15,
            width=1
        )

    surface = petit.render("RETOUR", True, couleur_texte)
    rect_texte = surface.get_rect(center=bouton.center)
    screen.blit(surface, rect_texte)

    return bouton

def dessiner_panneau_ville(ville):
    largeur_cote = min(330, int(WIDTH * 0.22))

    x = largeur_cote + 65
    largeur = WIDTH - 2 * x

    hauteur = min(HEIGHT - 150, int(HEIGHT * 0.80))
    y = (HEIGHT - hauteur) // 2

    hauteur_informations = 320
    image_largeur = int(largeur * 2 / 3)
    image_hauteur_max = max(1, hauteur - 95 - 30 - hauteur_informations - 30)

    if ville.image is not None:
        ratio_image = ville.image.get_width() / ville.image.get_height()

        image_hauteur = int(image_largeur / ratio_image)

        if image_hauteur > image_hauteur_max:
            image_hauteur = image_hauteur_max
            image_largeur_affichee = int(image_hauteur * ratio_image)
        else:
            image_largeur_affichee = image_largeur

        image_affichee = pygame.transform.smoothscale(
            ville.image,
            (max(1, image_largeur_affichee), max(1, image_hauteur))
        )
    else:
        image_hauteur = min(200, image_hauteur_max)
        image_largeur_affichee = image_largeur
        image_affichee = None

    rect = pygame.Rect(x, y, largeur, hauteur)

    pygame.draw.rect(screen, (5, 19, 37), rect, border_radius=15)
    pygame.draw.rect(screen, (0, 70, 105), rect, 2, border_radius=15)

    dessiner_texte(ville.nom.upper(), petit, VERT, x + 30, y + 25)
    dessiner_texte("INFORMATIONS DE LA VILLE", mini, GRIS, x + 30, y + 55)

    image_x = x + (largeur - image_largeur_affichee) // 2
    image_y = y + 95

    zone_image = pygame.Rect(
        image_x,
        image_y,
        image_largeur_affichee,
        image_hauteur
    )

    pygame.draw.rect(screen, (8, 35, 50), zone_image, border_radius=10)

    if image_affichee is not None:
        screen.blit(image_affichee, zone_image)
    else:
        message = mini.render("IMAGE NOT FOUND", True, GRIS)
        screen.blit(message, message.get_rect(center=zone_image.center))

    pygame.draw.rect(screen, BLEU, zone_image, 2, border_radius=10)

    infos_y = image_y + image_hauteur + 30

    dessiner_texte("PAYS", mini, GRIS, x + 30, infos_y)
    dessiner_texte(ville.pays, petit, BLANC, x + 30, infos_y + 23)

    dessiner_texte("POPULATION", mini, GRIS, x + 30, infos_y + 65)
    dessiner_texte(ville.population, petit, BLANC, x + 30, infos_y + 88)
    dessiner_texte("M d'habitants", petit, BLANC, x + 55, infos_y + 88)    

    dessiner_texte("SUPERFICIE ", mini, GRIS, x + 30, infos_y + 130)
    dessiner_texte(ville.superficie, petit, BLANC, x + 30, infos_y + 153)

    dessiner_texte("NOMBRES D'INFECTés", mini, GRIS, x + 30, infos_y + 195)
    dessiner_texte(str(ville.get_nb_malades()), petit, VERT, x + 30, infos_y + 218)

    dessiner_texte("NOMBRES DE MORTS", mini, GRIS, x + 30, infos_y + 260)
    dessiner_texte(str(ville.get_nb_deces()), petit, BLANC, x + 30, infos_y + 283)

def dessiner_panneau(x, y, largeur, hauteur, cote):
    rect = pygame.Rect(x, y, largeur, hauteur)

    pygame.draw.rect(screen, (5, 19, 37), rect, border_radius=15)
    pygame.draw.rect(screen, (0, 70, 105), rect, 2, border_radius=15)

def dessiner_fond_tech():
    screen.fill(FOND)
    decalage = int(temps * 5) % 45

    for x in range(0, WIDTH, 45):
        pygame.draw.line(screen, (15, 30, 48), (x, 0), (x, HEIGHT), 1)

    for y in range(0, HEIGHT, 45):
        pygame.draw.line(
            screen,
            (15, 30, 48),
            (0, y + decalage),
            (WIDTH, y + decalage),
            1
        )

    for p in particules:
        x, y, rayon, vitesse = p

        pygame.draw.circle(screen, (20, 75, 90), (int(x), int(y)), rayon)

        p[1] = p[1] - vitesse * 0.35

        if p[1] < 0:
            p[1] = HEIGHT
            p[0] = random.randint(0, WIDTH)

    ligne_y = int((temps * 25) % HEIGHT)
    pygame.draw.line(screen, (0, 45, 65), (0, ligne_y), (WIDTH, ligne_y), 1)

    largeur_panneau = min(330, int(WIDTH * 0.22))
    hauteur_panneau = min(HEIGHT - 150, int(HEIGHT * 0.80))
    position_y = (HEIGHT - hauteur_panneau) // 2

    dessiner_panneau(
        30,
        position_y,
        largeur_panneau,
        hauteur_panneau,
        "gauche"
    )

    dessiner_panneau(
        WIDTH - largeur_panneau - 30,
        position_y,
        largeur_panneau,
        hauteur_panneau,
        "droite"
    )

    longueur = 35

    pygame.draw.line(screen, VERT, (25, 25), (25 + longueur, 25), 2)
    pygame.draw.line(screen, VERT, (25, 25), (25, 25 + longueur), 2)

    pygame.draw.line(screen, VERT, (WIDTH - 25, 25), (WIDTH - 25 - longueur, 25), 2)
    pygame.draw.line(screen, VERT, (WIDTH - 25, 25), (WIDTH - 25, 25 + longueur), 2)

    pygame.draw.line(screen, VERT, (25, HEIGHT - 25), (25 + longueur, HEIGHT - 25), 2)
    pygame.draw.line(screen, VERT, (25, HEIGHT - 25), (25, HEIGHT - 25 - longueur), 2)

    pygame.draw.line(screen, VERT, (WIDTH - 25, HEIGHT - 25), (WIDTH - 25 - longueur, HEIGHT - 25), 2)
    pygame.draw.line(screen, VERT, (WIDTH - 25, HEIGHT - 25), (WIDTH - 25, HEIGHT - 25 - longueur), 2)

page = "menu"
ville_selectionnee = None
ville_survoilee = None
debut_survol = 0

running = True

while running:
    clock.tick(FPS)
    temps = temps + 0.015

    souris = pygame.mouse.get_pos()

    ville_survoilee_actuelle = None

    if page == "menu":
        for ville, rect in curseurs.items():
            if rect.collidepoint(souris):
                ville_survoilee_actuelle = ville
                break

    if ville_survoilee_actuelle != ville_survoilee:
        ville_survoilee = ville_survoilee_actuelle
        debut_survol = pygame.time.get_ticks()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                if page == "menu":
                    for ville, rect in curseurs.items():
                        if rect.collidepoint(event.pos):
                            ville_selectionnee = ville
                            ville_actuelle = Ville(ville)
                            page = "noir"
                            break

                elif page == "noir":
                    if bouton_retour.collidepoint(event.pos):
                        page = "menu"

    if page == "menu":
        screen.blit(background, (0, 0))

        for ville, rect in curseurs.items():
            if ville == ville_survoilee and pygame.time.get_ticks() - debut_survol >= DUREE_SURVOL * 1000:
                curseur_agrandi = pygame.transform.scale(curseur, TAILLE_CURSEUR)
                rect_agrandi = curseur_agrandi.get_rect(center=rect.center)
                screen.blit(curseur_agrandi, rect_agrandi)

                texte_ville = mini.render(ville, True, BLANC)
                texte_rect = texte_ville.get_rect(center=(rect.centerx, rect.top - 10))
                screen.blit(texte_ville, texte_rect)
            else:
                screen.blit(curseur, rect)

    elif page == "noir":
        dessiner_fond_tech()
        dessiner_panneau_ville(ville_actuelle)

        bouton_retour = dessiner_bouton_retour(souris)

        dessiner_texte("SYSTEM ONLINE", mini, VERT, 40, HEIGHT - 45)

    pygame.display.flip()

pygame.quit()
