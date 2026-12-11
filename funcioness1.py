import random
import pygame


#Función comida
def generar_comida(serpiente):
    while True:
        x_comida = random.randrange(0,600,25)
        y_comida = random.randrange(0,400,25)
        
        if (x_comida, y_comida) not in serpiente:
            return x_comida, y_comida
      
    

#Función dibujo serpiente
def dibujar_serpiente(ventana, serpiente, verde, negro):
    for segmento in serpiente[1:]:
        pygame.draw.rect(ventana, verde, (segmento[0], segmento[1], 25,25))
            
    #Dibujo de cabeza
    pygame.draw.rect(ventana, verde, (serpiente[0][0], serpiente[0][1], 25,25))
    
    #Dibujo de ojos
    pygame.draw.circle(ventana, negro, (serpiente[0][0] + 7, serpiente[0][1] + 7), 3)
    pygame.draw.circle(ventana, negro, (serpiente[0][0] + 18, serpiente[0][1] + 7), 3)
    
    
    
    
    
#Dibujo comida
def dibujar_comida(ventana, uva, x_comida, y_comida):
    pygame.draw.rect(ventana, uva,(x_comida, y_comida,25,25))
    

    
    
#Detección de Colisiones
def detectar_colision(serpiente):
    if serpiente[0][0] < 0 or serpiente[0][0] >= 600 or serpiente[0][1] < 0 or serpiente[0][1] >= 400:
        print("COLISIÓN CON LA PARED") 
        return True
        
    if serpiente [0] in serpiente[1:]:
        print("COLISIÓN CONTRA PROPIO CUERPO")
        return True
        
    return False






#Movimiento de serpiente
def mover_serpiente(puntuacion, comio, x_comida, y_comida, juego_terminado, partida_iniciada, 
                    juego_pausado, serpiente, x_direccion, y_direccion, tiempo_movimiento):
    if partida_iniciada == True and juego_pausado == False and juego_terminado == False and tiempo_movimiento >=150:
        if x_direccion != 0 or y_direccion != 0:
            nueva_posicion = (serpiente[0][0] + x_direccion, serpiente[0][1] + y_direccion)
            serpiente.insert(0, nueva_posicion)
            comio = False
            
            if serpiente[0] == (x_comida, y_comida):
                puntuacion = puntuacion + 1
                comio = True
               
                x_comida, y_comida = generar_comida(serpiente)
               
            if not comio:
                serpiente.pop()
               
            if detectar_colision(serpiente):
                juego_terminado = True
               
    return puntuacion, comio, x_comida, y_comida, juego_terminado
               
               
               




#Reinicio de partida
def reiniciar_partida(puntuacion, partida_iniciada, juego_pausado, juego_terminado, 
                      serpiente, x_comida, y_comida, x_direccion, y_direccion, tiempo_movimiento, comio):
    
        
    puntuacion = 0
    partida_iniciada = True
    juego_pausado =  False
    juego_terminado = False
    comio = False

    #Posición inicial serpiente
    serpiente = [(300,200),(275,200),(250,200)]

    #Posición inicial comida
    x_comida, y_comida = generar_comida(serpiente)
   

    #Dirección mov. de serpiente
    x_direccion = 0
    y_direccion = 0
    tiempo_movimiento = 0
    
    return puntuacion, comio, partida_iniciada, juego_pausado, juego_terminado, serpiente, x_comida, y_comida, x_direccion, y_direccion, tiempo_movimiento
    
    
    

       
       
#Control de movimientos
def controlar_direccion(event, x_direccion, y_direccion):
    
    if event.type == pygame.KEYDOWN:
        
        if event.key == pygame.K_UP and y_direccion == 0:
            x_direccion = 0
            y_direccion = -25
            
        elif event.key == pygame.K_DOWN and y_direccion == 0:
            x_direccion = 0
            y_direccion = 25
            
        elif event.key == pygame.K_RIGHT and x_direccion == 0:
            x_direccion = 25
            y_direccion = 0
        
        elif event.key == pygame.K_LEFT and x_direccion == 0:
            x_direccion = -25
            y_direccion = 0
            
    return x_direccion, y_direccion

    
    
