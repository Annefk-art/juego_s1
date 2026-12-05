import pygame

pygame.init()

ventana = pygame.display.set_mode((600, 400))

pygame.display.set_caption("Juego de la Serpiente")

blanco = (255,255,255)
negro = (0,0,0)
celeste = (130,200,229)

fuente_titulo = pygame.font.SysFont(None, 48)
fuente_instrucciones = pygame.font.SysFont(None, 28)

running = True

#Game loop
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    ventana.fill(blanco)
    
    titulo = fuente_titulo.render("JUEGO DE LA SERPIENTE", True, celeste)
    instrucciones = fuente_instrucciones.render("Presiona ENTER para comenzar", True, negro)

    ventana.blit(titulo, (105, 130))
    ventana.blit(instrucciones, (145, 210))
    
    pygame.display.update()

pygame.quit()
