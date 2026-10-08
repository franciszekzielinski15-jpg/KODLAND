meme_dict = {
            "CRINGE": "Coś wyjątkowo dziwnego lub zawstydzającego",
            "LOL": "Częsta reakcja na coś zabawnego",
            "ROFL":"odpowiedż na żart",
            "SHEESH":"lekka dezaprobata",
            "CREEPY":"straszny, złowieszczy",
            "AGGRO":"stać się agresywnym/zły"
            }
world = input("Wpisz słowo, którego nie rozumiesz (używaj wielkich liter!):")

if world in meme_dict.keys():
    print(world ,":" , meme_dict[world])

else:
    print("nie znaleziono słowa!")
