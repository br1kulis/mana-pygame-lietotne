# Mini-spēle "Cīnītāju pilsēta"
# Savāc dzeltenos cīnītājus (+1) un izvairies no sarkanajiem (-1).
# Spēle turpinās, līdz punkti nokrīt līdz 0. Tad vari pats nospiest pogu un sākt no jauna.
# Mērķis: uzlauzt savu rekordu!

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
SARKANS = (220, 50, 50)
ZALS = (0, 160, 90)
ZALS_GAISS = (0, 200, 120)

# ---------- 2. uzdevums: ātrums un mērķis ----------
ATRUMS = 5
MERKIS = 10              # pie 10 punktiem parādās ziņa "TU UZVARĒJI!" (spēle turpinās)
START_PUNKTI = 3         # ar cik punktiem sākas katra spēle
DRAUGU_SKAITS = 5
IENAIDNIEKU_SKAITS = 3

# ---------- 3. uzdevums: attēli (.png) un skaņa (.wav) ----------
bilde_speletajs = pygame.image.load("speletajs.png")
bilde_draugs = pygame.image.load("draugs.png")
bilde_ienaidnieks = pygame.image.load("ienaidnieks.png")
bilde_draugs = pygame.transform.scale(bilde_draugs, (40, 56))
skana = pygame.mixer.Sound("moneta.wav")

# ---------- Rekords (saglabājas failā rekords.txt) ----------
def ielade_rekordu():
    try:
        fails = open("rekords.txt", "r")
        skaitlis = int(fails.read())
        fails.close()
        return skaitlis
    except:
        return START_PUNKTI      # ja faila vēl nav

def saglaba_rekordu(skaitlis):
    fails = open("rekords.txt", "w")
    fails.write(str(skaitlis))
    fails.close()

rekords = ielade_rekordu()

# ---------- Palīgfunkcijas ----------
def jauna_vieta(platums, augstums):
    x = random.randint(0, PLATUMS - platums)
    y = random.randint(40, AUGSTUMS - augstums)
    return pygame.Rect(x, y, platums, augstums)

def jauna_spele():
    # Visu uzstāda no sākuma (izsauc spēles sākumā un nospiežot pogu)
    global speletajs, draugi, ienaidnieki, punkti, maks_punkti
    global speles_beigas, jauns_rekords, uzvaras_taimeris
    speletajs = pygame.Rect(325, 190, 50, 70)
    draugi = []
    for i in range(DRAUGU_SKAITS):
        draugi.append(jauna_vieta(40, 56))
    ienaidnieki = []
    for i in range(IENAIDNIEKU_SKAITS):
        ienaidnieki.append(jauna_vieta(50, 70))
    punkti = START_PUNKTI
    maks_punkti = START_PUNKTI      # cik augstu šajā spēlē esam tikuši
    speles_beigas = False
    jauns_rekords = False
    uzvaras_taimeris = 0            # cik ilgi rādīt "TU UZVARĒJI!"

fonts = pygame.font.SysFont("Arial", 40)
videjais_fonts = pygame.font.SysFont("Arial", 24)
mazais_fonts = pygame.font.SysFont("Arial", 16)
pulkstenis = pygame.time.Clock()

poga = pygame.Rect(PLATUMS // 2 - 110, 280, 220, 50)   # "Sākt no jauna" poga

jauna_spele()
darbojas = True

# ---------- Spēles cikls ----------
while darbojas:
    for notikums in pygame.event.get():
        if notikums.type == pygame.QUIT:
            darbojas = False
        # Klikšķis uz pogas (tikai kad spēle ir beigusies)
        if notikums.type == pygame.MOUSEBUTTONDOWN and speles_beigas:
            if poga.collidepoint(notikums.pos):
                jauna_spele()

    if not speles_beigas:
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

        # Dzeltenie: +1 punkts
        for i in range(len(draugi)):
            if speletajs.colliderect(draugi[i]):
                punkti += 1
                skana.play()
                draugi[i] = jauna_vieta(40, 56)
                if punkti > maks_punkti:
                    maks_punkti = punkti
                if punkti == MERKIS:
                    uzvaras_taimeris = 120       # 2 sekundes (60 kadri sekundē)

        # Sarkanie: -1 punkts
        for i in range(len(ienaidnieki)):
            if speletajs.colliderect(ienaidnieki[i]):
                punkti -= 1
                ienaidnieki[i] = jauna_vieta(50, 70)

        # Ja punkti ir 0 - spēle beidzas
        if punkti <= 0:
            punkti = 0
            speles_beigas = True
            if maks_punkti > rekords:
                rekords = maks_punkti
                jauns_rekords = True
                saglaba_rekordu(rekords)

        if uzvaras_taimeris > 0:
            uzvaras_taimeris -= 1

    # ---------- Zīmēšana ----------
    ekrans.fill(FONA_KRASA)
    for d in draugi:
        ekrans.blit(bilde_draugs, d.topleft)
    for e in ienaidnieki:
        ekrans.blit(bilde_ienaidnieks, e.topleft)
    ekrans.blit(bilde_speletajs, speletajs.topleft)

    # ---------- 4. uzdevums: norāde lietotājam ----------
    norade = mazais_fonts.render("Vadība: bultiņas | Dzeltenie +1, sarkanie -1 | 0 punkti = spēle beigusies",
                                 True, (200, 200, 200))
    ekrans.blit(norade, (10, 10))
    punktu_teksts = mazais_fonts.render("Punkti: " + str(punkti) + "   Rekords: " + str(max(rekords, maks_punkti)),
                                        True, BALTS)
    ekrans.blit(punktu_teksts, (PLATUMS - 200, 28))

    if uzvaras_taimeris > 0:
        uzvara = fonts.render("TU UZVARĒJI!", True, DZELTENS)
        ekrans.blit(uzvara, (PLATUMS // 2 - 120, AUGSTUMS // 2 - 20))

    # Spēles beigu ekrāns ar pogu
    if speles_beigas:
        tumsa = pygame.Surface((PLATUMS, AUGSTUMS))
        tumsa.set_alpha(180)                  # puscaurspīdīgs
        ekrans.blit(tumsa, (0, 0))

        beigas = fonts.render("SPĒLE BEIGUSIES", True, SARKANS)
        ekrans.blit(beigas, (PLATUMS // 2 - 160, 110))

        rezultats = videjais_fonts.render("Labākais šīs spēles rezultāts: " + str(maks_punkti), True, BALTS)
        ekrans.blit(rezultats, (PLATUMS // 2 - 160, 175))

        if jauns_rekords:
            jr = videjais_fonts.render("JAUNS REKORDS!", True, DZELTENS)
            ekrans.blit(jr, (PLATUMS // 2 - 85, 215))
        else:
            r = videjais_fonts.render("Rekords: " + str(rekords), True, (200, 200, 200))
            ekrans.blit(r, (PLATUMS // 2 - 60, 215))

        # Poga (mainās krāsa, kad pele ir virsū)
        if poga.collidepoint(pygame.mouse.get_pos()):
            pygame.draw.rect(ekrans, ZALS_GAISS, poga)
        else:
            pygame.draw.rect(ekrans, ZALS, poga)
        poga_teksts = videjais_fonts.render("Sākt no jauna", True, BALTS)
        ekrans.blit(poga_teksts, (poga.x + 40, poga.y + 10))

    pygame.display.flip()
    pulkstenis.tick(60)

pygame.quit()
