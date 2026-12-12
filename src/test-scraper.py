import requests
from bs4 import BeautifulSoup

dia_test = requests.get("https://old.palermo.com.ar/es/turf/ver-dia/24947")  #Hacer la request con el link

#print(dia_test.text)
#print("ver-carrera" in dia_test.text)

dia_texto = BeautifulSoup(dia_test.text, "html.parser") #Transforma el html (en texto), en html parser

links = dia_texto.find_all("a") #Busca todas las etiquetas <a>, o sea, todos los links.
                                #Lo que está adentro (href, la URL) lo sacás después con .get("href").
                                #find_all sirve con cualquier etiqueta: find_all("table") te da las tablas y find_all("tr"), las filas.

print(len(links))
print(links[:5])

#Consigamos ahora todos los ids de carreras en un dia

#href es un atributo de la etiqueta <a>: guarda la dirección a la que lleva el link, es texto
#" <a href="/es/turf/ver-carrera/12345">Carrera 1</a> "
#a.get("href") devuelve el texto del href

ids = []
for elem in links:
    direccion = elem.get("href")
    if direccion is not None:
        if "ver-carrera" in direccion:
            ids.append(int(direccion.split("/")[-1]))

print(ids)