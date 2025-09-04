import copy

def read_all_lines(myfile):
    with open(myfile, "r") as fichier:
        firstlist = fichier.readlines()
        sgdlist = copy.copy(firstlist[::2])
    return print(firstlist, "\n", "\n", sgdlist)

read_all_lines("text.txt")
