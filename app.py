import pygame
pygame.mixer.init()
pygame.display.init()
song=input("what song do you want to play? ")
if song=="Final Duet":
    pygame.mixer.music.load("Final Duet.mp3")
    pygame.mixer.music.play()
    screen=pygame.display.set_mode(size=(1000, 1000))
    while pygame.mixer.music.get_busy():
        screen.blit()
        pygame.image.load("Final Duet.jpg")
        pygame.display.flip()
