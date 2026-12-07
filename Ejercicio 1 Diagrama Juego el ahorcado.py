import random
palabras= ["DATOS","LOGICA","ARRAY"] 
jugar= "S"
while jugar== "S":
    palabra= random.choice(palabras)
    progreso= ["_"]* len(palabra)
    usadas= []
    intentos = 6
    while intentos > 0 and "_" in progreso:
        print("_".join(progreso),"intentos:",intentos)
        letra= input("Ingresa una letra: ").upper()
        if letra in usadas:
            print("Ya usaste esa letra.")
            continue
        usadas.append(letra)
        if letra in palabra:
            for i in range(len(palabra)):
                if palabra[i] == letra:
                    progreso[i] = letra
        else:
            intentos -= 1
    if "_" not in progreso:
        print("¡Felicidades! Adivinaste la palabra.")
    else:
        print("Game over. La palabra era:", palabra)
    jugar= input("¿Quieres jugar de nuevo? (S/N): ").upper()