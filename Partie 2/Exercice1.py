import pandas as pd

def native_csv_read(csvfile):
    with open(csvfile, "r") as fichier:
        csvfile = csv.DictReader(fichier)
        
        

native_csv_read("orders.csv")     