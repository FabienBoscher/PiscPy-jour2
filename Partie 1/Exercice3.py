def copy_characters(a,b,c):
    with open(a, "r") as fichier:
        a= "\n" +fichier.read(c)
    with open(b, "a") as fichier2:
        fichier2.write(a)


copy_characters("non.txt","oui.txt", 8)