# -*- coding: utf-8 -*-
import scraper
import sqlite3
from pathlib import Path
import time


RAIZ = Path(__file__).resolve().parent.parent
RUTA_DB = RAIZ / "data" / "palermo.db"
    
def guardar_carrera(conexion, info, resultados):
    conexion.execute("""INSERT OR IGNORE INTO carreras (
    id_dia,
    id_carrera, 
    fecha, 
    hora, 
    distancia_pista, 
    pista, 
    tiempo, 
    condicion) 
    VALUES (?,?,?,?,?,?,?,?)""", info)
    
    conexion.executemany("""INSERT OR IGNORE INTO resultados (
    id_carrera,
    posicion,
    numero,
    id_caballo,
    competidor,
    medicacion,
    margen,
    jockey,
    cuidador,
    caballeriza,
    peso,
    pagaria) 
    VALUES (?,?,?,?,?,?,?,?,?,?,?,?)""", resultados)
    
    conexion.commit()

def guardar_anio(anio):
    conexion = sqlite3.connect(RUTA_DB) 
    dias_reunion = scraper.reuniones(anio)  #Conseguimos la ID de todos los dias del anio en cuestion
    i=1
    for dia in dias_reunion:
        carreras_dia = scraper.obtener_ids(dia)     #Por cada dia las ID de sus carreras
        
        for carrera in carreras_dia:
            time.sleep(1)
            info, resultados = scraper.obtener_carrera(carrera)
            info = [dia] + info
            
            guardar_carrera(conexion, info, resultados)
        
        print(f"Guardado dia {i}/{len(dias_reunion)} ")
        i+=1
        
    conexion.close()

if __name__ == "__main__":
    anio = int(input("Año a scrapear: "))
    guardar_anio(anio)