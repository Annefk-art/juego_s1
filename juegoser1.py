import pygame
import random

pygame.init()

ventana = pygame.display.set_mode((600, 400))
#Velocidad serpiente
reloj = pygame.time.Clock()
tiempo_movimiento = 0

pygame.display.set_caption("Juego de la Serpiente")

blanco = (255,255,255)
negro = (0,0,0)
celeste = (130,200,229)
uva = (77,0,75)
verde = (153,204,51)
gris = (224,224,224)
rojo = (173,16,16)

fuente_titulo = pygame.font.SysFont(None, 48)
fuente_instrucciones = pygame.font.SysFont(None, 28)

#Variables incio de partida
puntuacion = 0
partida_iniciada = False
juego_pausado =  False
juego_terminado = False

#Posición inicial serpiente
x_serpiente = 300
y_serpiente = 200

#Posición inicial comida
x_comida = 400
y_comida = 300

#Dirección mov. de serpiente
x_direccion = 0
y_direccion = 0

running = True

#Game loop
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            
        if event.type == pygame.KEYDOWN:
            
            if event.key == pygame.K_p:
                juego_pausado = True
            
            elif event.key == pygame.K_c:
                juego_pausado = False
                
            elif event.key == pygame.K_m:
                juego_pausado = False
                partida_iniciada = False
                
            elif event.key == pygame.K_RETURN:
                partida_iniciada = True 
                
            if partida_iniciada == True and juego_pausado == False:
                if event.key == pygame.K_UP:
                    x_direccion = 0
                    y_direccion = -25
                    
                elif event.key == pygame.K_DOWN:
                    x_direccion = 0
                    y_direccion = 25
                    
                elif event.key == pygame.K_RIGHT:
                    x_direccion = 25
                    y_direccion = 0
                
                elif event.key == pygame.K_LEFT:
                    x_direccion = -25
                    y_direccion = 0
                    
            if juego_terminado == True and event.key == pygame.K_n:
                running = False
                
            elif juego_terminado == True and event.key == pygame.K_r:
                #Variables incio de partida
                 puntuacion = 0
                 partida_iniciada = True
                 juego_pausado =  False
                 juego_terminado = False

                 #Posición inicial serpiente
                 x_serpiente = 300
                 y_serpiente = 200

                 #Posición inicial comida
                 x_comida = random.randrange(0,600,25)
                 y_comida = random.randrange(0,400,25)

                 #Dirección mov. de serpiente
                 x_direccion = 0
                 y_direccion = 0
                 tiempo_movimiento = 0
                
    tiempo_movimiento = tiempo_movimiento + reloj.get_time ()
                    
    if partida_iniciada == True and juego_pausado == False and juego_terminado == False and tiempo_movimiento >=150:
        x_serpiente = x_serpiente + x_direccion
        y_serpiente = y_serpiente + y_direccion
        tiempo_movimiento = 0
        
        if x_serpiente < 0 or x_serpiente >= 600 or y_serpiente < 0 or y_serpiente >= 400:
                juego_terminado = True
                print("COLISIÓN DETECTADA")
            
    if x_serpiente == x_comida and y_serpiente == y_comida:
        puntuacion = puntuacion + 1
        
        while x_comida == x_serpiente and y_comida == y_serpiente:
                x_comida = random.randrange(0,600,25)
                y_comida = random.randrange(0,400,25)
                    
    if partida_iniciada == False:
        ventana.fill(blanco)
            
        titulo = fuente_titulo.render("JUEGO DE LA SERPIENTE", True, celeste)
        instruccion = fuente_instrucciones.render("Presiona ENTER para comenzar", True, negro)
        segunda_instruccion = fuente_instrucciones.render("Presione P para pausar", True, negro)

        ventana.blit(titulo, (90, 130))
        ventana.blit(instruccion, (145, 210))
        ventana.blit(segunda_instruccion, (190,260))
        
    elif juego_pausado == True:
        ventana.fill(blanco)
        
        texto_pausa = fuente_titulo.render("JUEGO EN PAUSA", True, rojo)
        texto_continuar = fuente_instrucciones.render("Presiona C para continuar", True, negro)
        texto_menu = fuente_instrucciones.render("Presiona M para volver al menú", True, negro)
        
        ventana.blit(texto_pausa,(145,110))
        ventana.blit(texto_continuar,(165,190))
        ventana.blit(texto_menu, (145,240))
        
    elif juego_terminado == True:
        ventana.fill(blanco)
        
        texto_gameover = fuente_titulo.render("GAME OVER", True, rojo)
        texto_puntuacionfin = fuente_instrucciones.render("Puntuación final: " + str(puntuacion), True, negro) 
        texto_reiniciar = fuente_instrucciones.render("Presione R para reiniciar", True, negro)
        texto_salida = fuente_instrucciones.render("Presione N para salir", True, negro)
        
        ventana.blit(texto_gameover,(195,130))
        ventana.blit(texto_puntuacionfin, (210,210))
        ventana.blit(texto_reiniciar, (60,260))
        ventana.blit(texto_salida,(330,260))
            
    else:
        ventana.fill(blanco)
        for x in range (0,600,25):
            pygame.draw.line(ventana, gris, (x,0), (x,400))
            
        for y in range (0,400,25):
            pygame.draw.line(ventana, gris, (0,y), (600,y))
        
        pygame.draw.rect(ventana, verde, (x_serpiente, y_serpiente, 25,25))
        pygame.draw.rect(ventana, uva,(x_comida, y_comida,25,25))
        
        texto_puntuacion = fuente_instrucciones.render("Puntuación = " + str(puntuacion), True, celeste)
        
        ventana.blit(texto_puntuacion,(10,10))
            
            
    pygame.display.update()
    reloj.tick(60)
    
pygame.quit()

