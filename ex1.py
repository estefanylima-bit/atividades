import pygame

pygame.init()

pygame.mixer.music.load('O Quanto Eu Amo Você.mp3')
pygame.mixer.music.play()
while pygame.mixer.music.get_busy():
    pygame.time.Clock().tick(10)