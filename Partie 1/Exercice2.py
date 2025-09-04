def write_text(a,b):
    with open(a, "w") as fichier:
        fichier.write(b)

write_text("oui.txt","oui oui oui")