meme_dict = {
            "CRINGE": "Algo excepcionalmente raro o embarazoso",
            "LOL": "Una respuesta común a algo gracioso",
            "67" : "no significa nada pero da risa",
            "CFFF" : "es una manera de decir xd mal escrito que xd significa un tipo de risa",
            "XD" : "algo que da risa",
            }

word = input("Escribe una palabra que no entiendas (¡con mayúsculas!): ")

if word in meme_dict.keys():
   print ("la palabra significa", meme_dict[word])
else:
  print ("no se encontro la palabra")
