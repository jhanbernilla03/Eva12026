protocolo = input("¿Por qué protocolo desea preguntar? ").upper()

if protocolo == "OSPF":
    distancia = 110
    print("Protocolo: " + protocolo + " - Distancia Administrativa: " + str(distancia))

elif protocolo == "RIP":
    distancia = 120
    print("Protocolo: " + protocolo + " - Distancia Administrativa: " + str(distancia))

elif protocolo == "EIGRP":
    distancia = 90
    print("Protocolo: " + protocolo + " - Distancia Administrativa: " + str(distancia))

elif protocolo == "BGP":
    distancia = 20
    print("Protocolo: " + protocolo + " - Distancia Administrativa: " + str(distancia))

else:
    print("El protocolo no es reconocido.")