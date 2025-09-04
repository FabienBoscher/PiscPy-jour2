def write_text_better(a,b):
    with open(a, "w") as fichier:
        fichier.write(b)

write_text_better("oui.txt","oui oui oui")

def copy_characters_better(a,b,c):
    with open(a, "r") as fichier:
        a= "\n" +fichier.read(c)
    with open(b, "a") as fichier2:
        fichier2.write(a)

copy_characters_better("non.txt","oui.txt", 7)