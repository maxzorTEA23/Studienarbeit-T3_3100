# Import Bibliotheken
from SPS import Einlesen
from Historie import schreibe_historie
import pandas as pd
from snap7.util import set_bool
import os

# Funktion zum Lesen der Variablen Lagerplätze und RFID_Code, aus der SPS -> danach Schreiben in bestehende CSV 
def Einlesen_CSV(plc):
    # Pfad zur CSV-Datei (relativ zu dieser Python-Datei)
    script_dir = os.path.dirname(os.path.abspath(__file__))
    csv_file = os.path.join(script_dir, 'CSV_Daten.csv')
    
    # Einlesen der bestehenden CSV Tabelle
    table = pd.read_csv(csv_file, sep=";")
    table.columns = table.columns.str.strip()
    # Einlesen der Werte nach Einlagerung von SPS
    Lagerplatz_x, Lagerplatz_y, Artikelnummer= Einlesen(plc)
    # überprüfung ob Code vorhanden (RFID vgl Barcode)
    code_maske = table["QR Code"].astype(str).str.strip() == str(Artikelnummer).strip()
    row = table.loc[code_maske]
    # Joining anhand des Codes 
    if not row.empty:
        table.loc[code_maske,"Lagerplatz x"] = Lagerplatz_x
        table.loc[code_maske, "Lagerplatz y"] = Lagerplatz_y
    # Speichern der neuen Tabelle mit aktualisierten Werten
        table.to_csv(csv_file, sep=";", index=False)
    schreibe_historie("Einlagerung", Artikelnummer,Lagerplatz_x,Lagerplatz_y)
    #print(table)
    