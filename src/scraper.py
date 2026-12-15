# -*- coding: utf-8 -*-
import requests
from bs4 import BeautifulSoup

def obtener_ids(id_dia):    #Dado un dia con reunion, devuelve los IDs de las carreras corridas ese dia
    dia_test = requests.get(f"https://old.palermo.com.ar/es/turf/ver-dia/{id_dia}")
    dia_test.encoding = "utf-8"
    
    dia_texto = BeautifulSoup(dia_test.text, "html.parser") 
    links = dia_texto.find_all("a") 
    
    ids = []
    for elem in links:
        direccion = elem.get("href")
        if direccion is not None:
            if "ver-carrera" in direccion:
                ids.append(int(direccion.split("/")[-1]))
    
    return ids

def obtener_carrera(id_carrera):    #Dada una carrera con su ID, devuelve la info de la carrera y sus resultados
    
    carrera_test = requests.get(f"https://old.palermo.com.ar/es/turf/ver-carrera/{id_carrera}")
    carrera_test.encoding = "utf-8"
    
    carrera_texto = BeautifulSoup(carrera_test.text, "html.parser")
    tablas = carrera_texto.find_all("table") 
    
    for elem in tablas:
        if "FECHA" in elem.text:
            tabla_info = elem
        if "PAGARIA" in elem.text:      
            tabla_resultados = elem
    
    info_carrera = []
    resultados = []
    
    for fila in tabla_info.find_all("tr"):
        if fila.get("class") is None:
            for celda in fila.find_all("td"):
                info_carrera.append(celda.get_text(strip=True))
                
    info_carrera = info_carrera[1:7]
    
    for fila in tabla_resultados.find_all("tr"):
        if fila.get("class") is None:   
            caballo = [id_carrera]
            
            for celda in fila.find_all("td"):
                corredor = celda.find("a")
                if corredor is not None:
                    direccion = corredor.get("href")
                    if direccion is not None:
                        caballo.append(int(direccion.split("/")[-1]))
                
                dato = celda.get_text(strip=True)
                caballo.append(dato)
            
            resultados.append(caballo)
            
    info_carrera = [id_carrera] + info_carrera
    
    return info_carrera, resultados

def reuniones(anio):    #Dado un anio devuelve el ID de todas las reuniones de ese anio
    
    reuniones_request = requests.get(f"https://old.palermo.com.ar/es/turf/calendario-de-carreras/{anio}")
    reuniones_request.encoding = "utf-8"
    reuniones_texto = BeautifulSoup(reuniones_request.text, "html.parser")
    
    links = reuniones_texto.find_all("a")
    
    ids_reuniones = []
    
    for elem in links:
        direccion = elem.get("href")
        if direccion is not None:
            if "ver-dia" in direccion:
                ids_reuniones.append(int(direccion.split("/")[-1]))
                
    return ids_reuniones


    
    
    