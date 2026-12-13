import requests
from bs4 import BeautifulSoup

#Dado un dia de carrera 

dia_test = requests.get("https://old.palermo.com.ar/es/turf/ver-dia/24947")  #Hacer la request con el link
dia_test.encoding = "utf-8"

dia_texto = BeautifulSoup(dia_test.text, "html.parser") #Transforma el html (en texto), en html parser

links = dia_texto.find_all("a") #Busca todas las etiquetas <a>, o sea, todos los links.
                                #Lo que está adentro (href, la URL) lo sacás después con .get("href").
                                #find_all sirve con cualquier etiqueta: find_all("table") te da las tablas y find_all("tr"), las filas.

#Consigamos ahora todos los IDs de carreras en un dia

#href es un atributo de la etiqueta <a>: guarda la dirección a la que lleva el link, es texto
#" <a href="/es/turf/ver-carrera/12345">Carrera 1</a> "
#a.get("href") devuelve el texto del href

ids = []
for elem in links:
    direccion = elem.get("href")
    if direccion is not None:
        if "ver-carrera" in direccion:
            ids.append(int(direccion.split("/")[-1]))

#print(ids)

#Ahora con los IDs de un dia, podemos mirar la data de cada carrera en ese dia

carrera_test = requests.get(f"https://old.palermo.com.ar/es/turf/ver-carrera/{ids[0]}")
carrera_test.encoding = "utf-8"

carrera_texto = BeautifulSoup(carrera_test.text, "html.parser")

tablas = carrera_texto.find_all("table") 

for elem in tablas:
    if "FECHA" in elem.text:
        tabla_info = elem
    if "PAGARIA" in elem.text:      #Nos quedamos con las dos primeras tablas
        tabla_resultados = elem

info_carrera = []


for fila in tabla_info.find_all("tr"):
    if fila.get("class") is None:
        for celda in fila.find_all("td"):
            info_carrera.append(celda.get_text(strip=True))
            
#Queremos una lista con los resultados

resultados = []

#for fila in tabla.find_all("tr"):   #Los datos de un caballo no tienen clase y los encabezados tienen clase "tabla_thead..."
   # print(str(fila.get("class")))

#Ahora ademas de cada resultado de la tabla podemos agregar la ID del caballo, la da la pagina
for fila in tabla_resultados.find_all("tr"):
    if fila.get("class") is None:   
        caballo = []
        
        for celda in fila.find_all("td"):
            corredor = celda.find("a")
            if corredor is not None:
                direccion = corredor.get("href")
                if direccion is not None:
                    caballo.append(int(direccion.split("/")[-1]))
            
            dato = celda.get_text(strip=True)
            caballo.append(dato)
            
        resultados.append(caballo)
    
print(resultados)
info_carrera = info_carrera[1:7]
print(info_carrera)





