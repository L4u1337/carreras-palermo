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
    dias_fallados = []
    carreras_falladas = []
    
    for dia in dias_reunion:
        ya_esta = conexion.execute(
            "SELECT 1 FROM carreras WHERE id_dia = ? LIMIT 1", (dia,)
            ).fetchone()
        if ya_esta is not None: 
            continue
        
        try: 
            carreras_dia = scraper.obtener_ids(dia)
        except Exception as error:
            dias_fallados.append(dia)
            print(f"Falló el día {dia}: {error}")
            continue    
        
        for carrera in carreras_dia:
            time.sleep(1)
            
            try:
                info, resultados = scraper.obtener_carrera(carrera)
                info = [dia] + info
            except Exception as error:
                carreras_falladas.append(carrera)
                print(f"Falló la carrera {carrera}: {error}")
            
            guardar_carrera(conexion, info, resultados)
        
        print(f"Guardado dia {i}/{len(dias_reunion)} ")
        i+=1
    
    conexion.close()
    
    if dias_fallados != [] or carreras_falladas != [] : return dias_fallados, carreras_falladas

if __name__ == "__main__":
    anio = int(input("Año a scrapear: "))
    guardar_anio(anio)