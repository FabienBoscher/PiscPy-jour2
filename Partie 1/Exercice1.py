def read_one_line(a):
    with open(a, "r") as fichier:
        content = fichier.read()
    print(content)

read_one_line("oui.txt")