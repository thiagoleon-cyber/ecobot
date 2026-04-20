def ideas_manualidades():
    ideas = {
        "botella plastica" : "bebedero de pajaros",
        "bolsas de plastico" : "bolsas redusibles",
        "algodon" : "nuevos instrumento para pintar",
        "caneca de metal" : "metal fundido"
        "pitillos" : "pitillos reusables"
    }
    elementos = input("cuales elementos tienes").lower()
    if elementos in ideas : 
        print (f"con {elementos} puedes usarlo en {ideas[elementos]}")
    else :
        print("losiento este elemento no esta disponible")

ideas_manualidades()
