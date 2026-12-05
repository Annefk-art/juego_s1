import pygame

pygame.init()

ventana = pygame.display.set_mode((600, 400))

pygame.display.set_caption("Juego de la Serpiente")

blanco = (255,255,255)
negro = (0,0,0)
celeste = (130,200,229)
uva = (77,0,75)
verde = (153,204,51)

fuente_titulo = pygame.font.SysFont(None, 48)
fuente_instrucciones = pygame.font.SysFont(None, 28)

#Variables incio de partida
puntuacion = 0
partida_iniciada = False

#Posición inicial serpiente
x_serpiente = 300
y_serpiente = 200

#Posición inicial comida
x_comida = 400
y_comida = 300

running = True

#Game loop
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RETURN:
                partida_iniciada = True
                
    if partida_iniciada == False:
        ventana.fill(blanco)
            
        titulo = fuente_titulo.render("JUEGO DE LA SERPIENTE", True, celeste)
        instrucciones = fuente_instrucciones.render("Presiona ENTER para comenzar", True, negro)

        ventana.blit(titulo, (105, 130))
        ventana.blit(instrucciones, (145, 210))
            
    else:
        ventana.fill(blanco)
        pygame.draw.rect(ventana, uva,(x_comida, y_comida,25,25))
        
        texto_puntuacion = fuente_instrucciones.render("Puntuación = " + str(puntuacion), True, celeste)
        
        ventana.blit(texto_puntuacion,(10,10))
            
            
            
    pygame.display.update()

pygame.quit()

