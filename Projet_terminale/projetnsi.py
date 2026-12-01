
import pygame

pygame.init()

FPS = 60

info = pygame.display.Info()
WIDTH = info.current_w
HEIGHT = info.current_h

screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.FULLSCREEN)
pygame.display.set_caption("Mon jeu")

clock = pygame.time.Clock()

background = pygame.image.load(
    "/Users/STI29/Desktop/Projet_terminale/carte.png"
).convert()

background = pygame.transform.scale(background, (WIDTH, HEIGHT))

curseur = pygame.image.load(
    "/Users/STI29/Desktop/Projet_terminale/c2.png"
).convert_alpha()

curseur = pygame.transform.scale(curseur, (25,25))


posiions = """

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
"Asùncion": (0.275, 0.668),




"""""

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

button_retour = pygame.Rect(30, 30, 180, 60)
font = pygame.font.SysFont("Arial", 30)

page = "menu"
ville_selectionnee = None

running = True

while running:
    clock.tick(FPS)

    mouse_pos = pygame.mouse.get_pos()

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
                            page = "noir"
                            break

                elif page == "noir":
                    if button_retour.collidepoint(event.pos):
                        page = "menu"

    if page == "menu":
        screen.blit(background, (0, 0))

        for ville, rect in curseurs.items():
            screen.blit(curseur, rect)

    elif page == "noir":
        screen.fill((0, 0, 0))

        color = (180, 50, 50) if button_retour.collidepoint(mouse_pos) else (120, 30, 30)

        pygame.draw.rect(screen, color, button_retour, border_radius=10)

        text = font.render("RETOUR", True, (255, 255, 255))
        text_rect = text.get_rect(center=button_retour.center)

        screen.blit(text, text_rect)

    pygame.display.flip()

pygame.quit()
