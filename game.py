import pygame
pygame.init()
screen=pygame.display.set_mode((500,500))
pygame.display.set_caption("A cute bunny")
bg=pygame.transform.scale(pygame.image.load("bg.jpeg").convert(),(500,500))
hi=pygame.transform.scale(pygame.image.load("hi.png").convert_alpha(),(200,200))
hi_rect=hi.get_rect(center=(250,220))
text=pygame.font.Font(None,36).render("a cute bunny",True,pygame.Color("red"))
text_rect=text.get_rect(center=(250,350))
clock=pygame.time.Clock()
while True:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()
    screen.blit(bg,(0,0))
    screen.blit(hi,hi_rect)
    screen.blit(text,text_rect)
    pygame.display.flip()
    clock.tick(30)