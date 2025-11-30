import pygame
from menu import *


boton_manual = pygame.Rect(100, 200, 300, 60)
boton_csv = pygame.Rect(100, 300, 300, 60)
boton_volver = crear_elemento_juego("texturas/textura_respuesta.jpg",100,40,10,10)

def administrar_botones(pos_mouse:tuple, datos_juego:dict) -> str:
    ventana = "personalizada"
    if boton_volver["rectangulo"].collidepoint(pos_mouse):
        SONIDO_CLICK.play()
        return "menu"

    return ventana

def pantalla_agregar_preguntas(pantalla: pygame.Surface, cola_eventos: list[pygame.event.Event]):
    for evento in cola_eventos:
        if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
            if boton_manual.collidepoint(evento.pos):
                return "agregar_manual"
            elif boton_csv.collidepoint(evento.pos):
                return "agregar_csv"
    pygame.draw.rect(pantalla, (0, 150, 80), boton_manual)
    pygame.draw.rect(pantalla, (150, 80, 0), boton_csv)

    texto1 = FUENTE_ARIAL_20.render("Agregar pregunta manualmente", True, (COLOR_BLANCO))
    texto2 = FUENTE_ARIAL_20.render("Agregar preguntas por archivo CSV", True, (COLOR_BLANCO))

    pantalla.blit(texto1, (boton_manual.x + 20, boton_manual.y + 15))
    pantalla.blit(texto2, (boton_csv.x + 20, boton_csv.y + 15))


nueva_pregunta = {
    "pregunta": "",
    "respuesta1": "",
    "respuesta2": "",
    "respuesta3": "",
    "respuesta_correcta": "",
    "categoria": "",
    "dificultad": ""
}
campo_actual = "pregunta"

def pantalla_agregar_manual(pantalla:pygame.Surface, cola_eventos:list[pygame.event.Event],cadena:str) -> str:
    ventana = "agregar_manual"
    for evento in cola_eventos:
        for c in cadena:
            if ord(c) < 128:
                nueva_pregunta[campo_actual] += c
        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_BACKSPACE:
                nueva_pregunta[campo_actual] = nueva_pregunta[campo_actual][:-1]
            else:
                if evento.key == pygame.K_RETURN:
                    campo_actual = "pregunta"
                    nueva_pregunta["pregunta"] = nueva_pregunta["pregunta"].strip()
                    nueva_pregunta["respuesta1"] = nueva_pregunta["respuesta1"].strip()
                    nueva_pregunta["respuesta2"] = nueva_pregunta["respuesta2"].strip()
                    nueva_pregunta["respuesta3"] = nueva_pregunta["respuesta3"].strip()
                    nueva_pregunta["respuesta_correcta"] = nueva_pregunta["respuesta_correcta"].strip()
                    nueva_pregunta["categoria"] = nueva_pregunta["categoria"].strip()
                    nueva_pregunta["dificultad"] = nueva_pregunta["dificultad"].strip()
                    return "menu"

def guardar_csv(nombre_archivo: str, nueva_pregunta:list, separador: str = ";") -> bool:
    if type(nueva_pregunta) != list or len(nueva_pregunta) == 0:
        return False
    diccionario = nueva_pregunta[0]
    if type(diccionario) != dict:
        return False
    cabecera = crear_cabecera(diccionario, separador)
    with open(nombre_archivo, "w", encoding="utf-8") as archivo:
        archivo.write(f"{cabecera}\n")
        indice = 0
        while indice < len(nueva_pregunta):
            dato = crear_dato_csv(nueva_pregunta[indice], separador)
            archivo.write(dato)
            if indice < len(nueva_pregunta) - 1:
                archivo.write("\n")
            indice += 1

    return True

def crear_cabecera(diccionario: dict, separador: str = ",") -> str:
    if type(diccionario) == dict:
        lista_claves = list(diccionario.keys())
        cabecera = unir_cadena(lista_claves, separador)
    else:
        cabecera = ""
    return cabecera
       
def crear_dato_csv(diccionario :dict, separador: str = ",") -> str:
    if type(diccionario) == dict:
        lista_valores = list(diccionario.values())
        dato = unir_cadena(lista_valores, separador)
    else:
        dato = ""
    return dato

def unir_cadena(lista:list,separador:str) -> str:
    if type(lista) != list or type(separador) != str:
        return ""
    
    cadena_nueva = ""
    for i in range(len(lista)):
        if i == len(lista) - 1:
            cadena_nueva += f"{str(lista[i])}"
        else:
            cadena_nueva += f"{str(lista[i])}{separador}"
        
    return cadena_nueva

guardar_csv("agregar_preguntas.csv", nueva_pregunta, separador=";")