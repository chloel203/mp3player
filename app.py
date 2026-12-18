import pygame
pygame.mixer.init()
pygame.display.init()
playlist=[
    {"name":"Final Duet", "mp3":"Final Duet.mp3", "image":"Final Duet.jpg"},
    {"name":"Finale", "mp3":"Finale.mp3", "image" : "Finale.png"}
]
for index, item in enumerate(playlist):
    print(index, ":", item["name"])
song=int(input("what song do you want to play? "))
screen=pygame.display.set_mode(size=(1000, 1000))
while True:
    pygame.mixer.music.load(playlist[song]["mp3"])
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        screen.blit(image, (0,0))
        image=pygame.image.load(playlist[song]["image"])
        pygame.display.flip()
for event in pygame.mixer:
    if event.type == pygame.KEYDOWN:
        if event.type == pygame.K_SPACE:
            pygame.mixer.pause()