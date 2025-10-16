meme_dict = {
            "CRINGE": "Algo excepcionalmente raro o embarazoso",
            "LOL": "Una respuesta común a algo gracioso",
            "XD":"una forma de reirse por chat", 
            "AFK":"lejos del teclado"}
print ("hola ,estas en el diccionario de palabras nuevas estas son la palabras CRINGE,LOL,XD,AFK")
for i in range(5):
    word = input("Escribe una palabra que no entiendas (¡con mayúsculas!): ")
    if word in meme_dict.keys():
        # ¿Qué debemos hacer si se encuentra la palabra?
        print(meme_dict[word])
    else:
        # ¿Qué hacer si no se encuentra la palabra?
        print ("esa palabra no esta en el diccionario")
