meme_dict = {
            "CRINGE": "Algo excepcionalmente raro o embarazoso",
            "LOL": "Una respuesta común a algo gracioso",
            "+1000 de aura": "Cuando haces algo epico",
            }

print("Estas son las palabras que puedes consultar", meme_dict.keys())

word = input("Que palabra quieres conocer")

if word in  meme_dict.keys():
    print(meme_dict[word])
else:
    print("esta  palabra no esta")
