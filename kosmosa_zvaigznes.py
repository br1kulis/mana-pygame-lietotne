# Mini-spēle "Kosmosa zvaigznes"
# Tēma: Kosmoss. Savāc 10 zvaigznes un izvairies no sarkanā meteorīta!

import pygame
import random

pygame.init()
pygame.mixer.init()

# ---------- 1. uzdevums: tēma, krāsas un nosaukums ----------
PLATUMS = 600
AUGSTUMS = 400
ekrans = pygame.display.set_mode((PLATUMS, AUGSTUMS))
pygame.display.set_caption("Kosmosa zvaigznes")

MELNS_ZILS = (10, 10, 40)      # fons - tumšs kosmoss
BALTS = (255, 255, 255)
DZELTENS = (255, 215, 0)       # zvaigzne (moneta)
ZALS = (0, 200, 120)           # spēlētājs
SARKANS = (220, 50, 50)        # šķērslis

# ---------- 2. uzdevums: ātrums un mērķis ----------
ATRUMS = 5                     # spēlētāja ātrums (maini, lai spēle būtu ātrāka/lēnāka)
MERKIS = 10                    # cik punkti jāiegūst, lai uzvarētu

# ---------- 3. uzdevums: skaņa (.wav) ----------
skana = pygame.mixer.Sound("moneta.wav")

# ---------- Objekti ----------
speletajs = pygame.Rect(280, 180, 40, 40)   # x, y, platums, augstums
zvaigzne = pygame.Rect(random.randint(0, PLATUMS - 20), random.randint(0, AUGSTUMS - 20), 20, 20)
skerslis = pygame.Rect(random.randint(0, PLATUMS - 50), random.randint(0, AUGSTUMS - 50), 50, 50)

punkti = 0

# ---------- Fonti ----------
fonts = pygame.font.SysFont("Arial", 40)
mazais_fonts = pygame.font.SysFont("Arial", 16)

pulkstenis = pygame.time.Clock()
darbojas = True

# ---------- Spēles cikls ----------
while darbojas:
    # 1) Notikumi (piem., loga aizvēršana)
    for notikums in pygame.event.get():
        if notikums.type == pygame.QUIT:
            darbojas = False

    # 2) Kustība (tikai kamēr spēle nav uzvarēta)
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

        # Neļaujam spēlētājam izbraukt no ekrāna
        speletajs.clamp_ip(ekrans.get_rect())

        # 3) Sadursmes
        if speletajs.colliderect(zvaigzne):
            punkti += 1
            skana.play()                                   # skaņas efekts
            zvaigzne.x = random.randint(0, PLATUMS - 20)   # zvaigzne parādās citur
            zvaigzne.y = random.randint(0, AUGSTUMS - 20)

        # Bonuss: "bīstamais šķērslis" atņem punktu
        if speletajs.colliderect(skerslis) and punkti > 0:
            punkti -= 1
            skerslis.x = random.randint(0, PLATUMS - 50)
            skerslis.y = random.randint(0, AUGSTUMS - 50)

    # 4) Zīmēšana
    ekrans.fill(MELNS_ZILS)
    pygame.draw.rect(ekrans, ZALS, speletajs)
    pygame.draw.rect(ekrans, DZELTENS, zvaigzne)
    pygame.draw.rect(ekrans, SARKANS, skerslis)

    # ---------- 4. uzdevums: lietotāja norāde (UX) ----------
    norade = mazais_fonts.render("Vadība: bultiņas | Mērķis: 10 p.", True, (200, 200, 200))
    ekrans.blit(norade, (10, 10))
    punktu_teksts = mazais_fonts.render("Punkti: " + str(punkti), True, BALTS)
    ekrans.blit(punktu_teksts, (PLATUMS - 100, 10))

    # Uzvaras ziņa
    if punkti >= MERKIS:
        uzvara = fonts.render("TU UZVARĒJI!", True, DZELTENS)
        ekrans.blit(uzvara, (PLATUMS // 2 - 120, AUGSTUMS // 2 - 20))

    pygame.display.flip()
    pulkstenis.tick(60)   # 60 kadri sekundē

pygame.quit()
