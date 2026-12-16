import pygame
pygame.mixer.init()
pygame.display.init()
playlist=[
    {"name":"Final Duet", "mp3":"Final Duet.mp3", "image":"Final Duet.jpg"},
          {"Finale": "Finale.mp3" and "Finale.png"}
]
song=input("what song do you want to play? ")
screen=pygame.display.set_mode(size=(1000,1000))
image=pygame.image.load("Final Duet.jpg")
image1=pygame.image.load("Finale.png")
if song=="Final Duet":
    pygame.mixer.music.load("Final Duet.mp3")
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        screen.blit(image, (0,0))
        pygame.image.load("Final Duet.jpg")
        pygame.display.flip()
if song=="Finale":
    pygame.mixer.music.load("Finale.mp3")
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        screen.blit(image1, (0,0))
        pygame.image.load("Finale.png")
        pygame.display.flip()
for event in pygame.mixer:
    if event.type == pygame.KEYDOWN:
        if event.type == pygame.K_SPACE:
            pygame.mixer.pause()