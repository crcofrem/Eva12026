protocolo = input("Ingrese el protocolo: ")

if protocolo == "OSPF":
    print("El protocolo OSPF tiene una distancia administrativa de 110")
elif protocolo == "RIP":
    print("El protocolo RIP tiene una distancia administrativa de 120")
elif protocolo == "EIGRP":
    print("El protocolo EIGRP tiene una distancia administrativa de 90")
elif protocolo == "BGP":
    print("El protocolo BGP tiene una distancia administrativa de 20")
else:
    print("Protocolo no encontrado.")