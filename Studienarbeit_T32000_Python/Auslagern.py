# Import Bibliotheken
from SPS import Schreiben
from Historie import schreibe_historie
from snap7.util import set_bool 
import pandas as pd
import os

# Funktion zur Steuerung des Auftragsbasierenden Auslagerns
def Auslagern(plc, Code_Scanner):
    # Pfad zur CSV-Datei (relativ zu dieser Python-Datei)
    script_dir = os.path.dirname(os.path.abspath(__file__))
    csv_file = os.path.join(script_dir, 'CSV_Daten.csv')
    
    # Bestehende CSV Tabelle auslesen
    table = pd.read_csv(csv_file, sep=";")
    table.columns = table.columns.str.strip()
    # QR Code Scannen
    # Sicherstellen das eine Zeile gefiltert wird auf Scanner wert
    print(list(table.columns))
    row = table.loc[table["QR Code"].astype(str) == Code_Scanner]
    # Überprüfen ob die Zeile Leer ist 
    if not row.empty:
        # erste Zeile auswählen welche gefunden wurde
        Entry = row.iloc[0]
        # Feststellen ob Material eingelagert wurde
        if pd.isna(Entry["Lagerplatz x"]) or pd.isna(Entry["Lagerplatz y"]):
            print("Material nicht eingelagert!")
            return
        # Lagerplätze und Barcode setzen 
        Lagerplatz_x = int(Entry["Lagerplatz x"])
        Lagerplatz_y = int(Entry["Lagerplatz y"])
        QRcode = int(Entry["QR Code"])
        Material = str(Entry["Materialname"])
        # Schreiben der Werte in SPS Code über Snap7
        Schreiben(plc, Lagerplatz_x, Lagerplatz_y, Material)
        schreibe_historie("Auslagerung", QRcode,Lagerplatz_x,Lagerplatz_y)
        print(f"Auslagerung gestartet: {QRcode} → ({Lagerplatz_x}, {Lagerplatz_y})")
        
       

    else:
<<<<<<< HEAD
        # Fehlermeldung falls Barcode nicht gefunden wird 
=======
        # Fehlermeldung falls QR Code nicht gefunden wird 
>>>>>>> 0033cb8ed32e732dff89ebf62da0b71973230c6a
        print("QR Code nicht gefunden")
