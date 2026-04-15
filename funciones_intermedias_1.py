#1
print("")
matriz = [ [10, 15, 20], [3, 7, 14] ]
cantantes = [
    {"nombre": "Ricky Martin", "pais": "Puerto Rico"},
    {"nombre": "Chayanne", "pais": "Puerto Rico"}
]
ciudades = {
    "México": ["Ciudad de México", "Guadalajara", "Cancún"],
    "Chile": ["Santiago", "Concepción", "Viña del Mar"]
}

coordenadas = [
    {"latitud": 8.2588997, "longitud": -84.9399704}
]

matriz[1][0] = 6
cantantes[0]["nombre"] = "Enrique Martin Morales"
ciudades["México"][2] = "Monterrey"
coordenadas[0]["latitud"]=9.9355431

print(matriz)
print(cantantes)
print(ciudades)
print(coordenadas)


#2
print("")
cantantes = [
    {"nombre": "Ricky Martin", "pais": "Puerto Rico"},
    {"nombre": "Chayanne", "pais": "Puerto Rico"},
    {"nombre": "José José", "pais": "México"},
    {"nombre": "Juan Luis Guerra", "pais": "República Dominicana"}
]
def iterarDiccionario(lista):
    for dic in lista:
        texto = []
        for clave, valor in dic.items():
            texto.append(f"{clave} - {valor}")
        print(", ".join(texto))

iterarDiccionario(cantantes)

#3
print("")
def iterarDiccionario2(llave, lista):
    for dic in lista:
        print(dic[llave])

iterarDiccionario2("nombre", cantantes)

#4
print("")
costa_rica = {
    "ciudades": ["San José", "Limón", "Cartago", "Puntarenas"],
    "comidas": ["gallo pinto", "casado", "tamales", "chifrijo", "olla de carne"]
}
def imprimirInformacion(diccionario):
    for clave in diccionario:
        print(len(diccionario[clave]),  clave.upper())
        
        for valor in diccionario[clave]:
            print(valor)
        
        print()  
imprimirInformacion(costa_rica)