# -*- coding: utf-8 -*-

import sqlite3
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
RUTA_DB = RAIZ / "data" / "palermo.db"

conexion = sqlite3.connect(RUTA_DB) #Habre el archivo de la DB, si no existe lo crea 

conexion.execute("""
CREATE TABLE IF NOT EXISTS carreras (
    id_carrera INTEGER PRIMARY KEY,
    id_dia INTEGER,
    fecha TEXT,
    hora TEXT,
    distancia_pista TEXT,
    pista TEXT,
    tiempo TEXT,
    condicion TEXT
)
""")

conexion.execute("""
CREATE TABLE IF NOT EXISTS resultados (
    id_carrera INTEGER,
    id_caballo INTEGER,
    posicion TEXT,
    numero TEXT,
    competidor TEXT,
    medicacion TEXT,
    margen TEXT,
    jockey TEXT,
    cuidador TEXT,
    caballeriza TEXT,
    peso TEXT,
    pagaria TEXT,
 
    PRIMARY KEY (id_carrera, id_caballo) )
""")

conexion.commit()
conexion.close()

