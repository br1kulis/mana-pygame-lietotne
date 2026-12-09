# Mini-spēle "Cīnītāju pilsēta"
# Tēma: cīņas spēle. Savāc 10 dzeltenos cīnītājus un izvairies no sarkanajiem!

import pygame
import random

pygame.init()
pygame.mixer.init()

# ---------- 1. uzdevums: nosaukums un krāsas ----------
PLATUMS = 700
AUGSTUMS = 450
ekrans = pygame.display.set_mode((PLATUMS, AUGSTUMS))
pygame.display.set_caption("Cīnītāju pilsēta")

FONA_KRASA = (40, 30, 60)
BALTS = (255, 255, 255)
DZELTENS = (255, 215, 0)

# ---------- 2. uzdevums: ātrums un mērķis ----------
ATRUMS = 5
MERKIS = 10
DRAUGU_SKAITS = 5        # cik dzeltenie cilvēciņi ir ekrānā vienlaicīgi
IENAIDNIEKU_SKAITS = 3   # cik sarkanie cilvēciņi ir ekrānā vienlaicīgi

# ---------- 3. uzdevums: attēli (.png) un skaņa (.wav) ----------
bilde_speletajs = pygame.image.load("speletajs.png")
bilde_draugs = pygame.image.load("draugs.png")
bilde_ienaidnieks = pygame.image.load("ienaidnieks.png")

# Samazinām draugus, lai tie būtu mazāki par spēlētāju
bilde_draugs = pygame.transform.scale(bilde_draugs, (40, 56))

skana = pygame.mixer.Sound("moneta.wav")

# ---------- Objekti ----------
speletajs = pygame.Rect(325, 190, 50, 70)

def jauna_vieta(platums, augstums):
    # Izveido taisnstūri nejaušā vietā ekrānā
    x = random.randint(0, PLATUMS - platums)
    y = random.randint(40, AUGSTUMS - augstums)   # 40, lai nebūtu zem teksta
    return pygame.Rect(x, y, platums, augstums)

# Saraksti: vairāki dzeltenie un vairāki sarkanie vienlaicīgi
draugi = []
for i in range(DRAUGU_SKAITS):
    draugi.append(jauna_vieta(40, 56))

ienaidnieki = []
for i in range(IENAIDNIEKU_SKAITS):
    ienaidnieki.append(jauna_vieta(50, 70))

punkti = 0

fonts = pygame.font.SysFont("Arial", 40)
mazais_fonts = pygame.font.SysFont("Arial", 16)
pulkstenis = pygame.time.Clock()
darbojas = True

# ---------- Spēles cikls ----------
while darbojas:
    for notikums in pygame.event.get():
        if notikums.type == pygame.QUIT:
            darbojas = False

    if punkti < MERKIS:
        taustini = pygame.key.get_pressed()
        if taustini[pygame.K_LEFT]:
            speletajs.x -= ATRUMS
        if taustini[pygame.K_RIGHT]:
            speletajs.x += ATRUMS
        if taustini[pygame.K_UP]:
            speletajs.y -= ATRUMS
        if taustini[pygame.K_DOWN]:
            speletajs.y += ATRUMS
        speletajs.clamp_ip(ekrans.get_rect())

        # Sadursmes ar dzeltenajiem: +1 punkts
        for i in range(len(draugi)):
            if speletajs.colliderect(draugi[i]):
                punkti += 1
                skana.play()
                draugi[i] = jauna_vieta(40, 56)   # šis cilvēciņš parādās citur

        # Sadursmes ar sarkanajiem: -1 punkts (bonuss)
        for i in range(len(ienaidnieki)):
            if speletajs.colliderect(ienaidnieki[i]):
                if punkti > 0:
                    punkti -= 1
                ienaidnieki[i] = jauna_vieta(50, 70)

    # ---------- Zīmēšana ----------
    ekrans.fill(FONA_KRASA)

    for d in draugi:
        ekrans.blit(bilde_draugs, d.topleft)
    for e in ienaidnieki:
        ekrans.blit(bilde_ienaidnieks, e.topleft)
    ekrans.blit(bilde_speletajs, speletajs.topleft)

    # ---------- 4. uzdevums: norāde lietotājam ----------
    norade = mazais_fonts.render("Vadība: bultiņas | Mērķis: 10 p. | Dzeltenie +1, sarkanie -1",
                                 True, (200, 200, 200))
    ekrans.blit(norade, (10, 10))
    punktu_teksts = mazais_fonts.render("Punkti: " + str(punkti), True, BALTS)
    ekrans.blit(punktu_teksts, (PLATUMS - 100, 10))

    if punkti >= MERKIS:
        uzvara = fonts.render("TU UZVARĒJI!", True, DZELTENS)
        ekrans.blit(uzvara, (PLATUMS // 2 - 120, AUGSTUMS // 2 - 20))

    pygame.display.flip()
    pulkstenis.tick(60)

pygame.quit()
