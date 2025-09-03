meme_dict = {
            "CRINGE": "Algo excepcionalmente raro o embarazoso",
            "LOL": "Una respuesta común a algo gracioso",
word =input("Escribe una palabra que no entiendas ():").upper() 
if word in meme_dict.keys():
    print("el significado es", meme_dict [word])
else:
    print("No se encuentra esta palabra en el diccionario")
