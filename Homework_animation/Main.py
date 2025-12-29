import pygame
import time
pygame.init()
pygame.mixer.init()
screen= pygame.display.set_mode((600,600))

song= pygame.mixer.Sound('Homework_animation/newyearsong.mp3')




slide1= pygame.image.load('Homework_animation/page2.jpg')
slide1= pygame.transform.scale(slide1,(600,600))



running = True

while running:
    screen.blit(slide1, (0,0))
    song.play()
    for event in pygame.event.get():
        if event == pygame.QUIT:
            running= False
    pygame.display.update()
    time.sleep(3)

    slide2= pygame.image.load('Homework_animation/page3.jpg')
    slide2= pygame.transform.scale(slide2,(600,600))
    screen.blit(slide2, (0,0))
    pygame.display.update()
    time.sleep(3)
pygame.quit()



