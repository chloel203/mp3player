import pygame
pygame.mixer.init()
pygame.display.init()
song=input("what song do you want to play? ")
if song=="Final Duet":
    pygame.mixer.music.load("Final Duet.mp3")
    pygame.mixer.music.play()
    pygame.time.wait(132000)
    screen=pygame.display.set_mode(size=(1000,1000))
    image=pygame
    while pygame.mixer.music.get_busy():
        screen.blit(image, (0,0))
        pygame.image.load("Final Duet.jpg")
        pygame.display.flip()
for event in pygame.mixer:
    if event.type == pygame.K_SPACE:
        pygame.mixer.music.pause()
