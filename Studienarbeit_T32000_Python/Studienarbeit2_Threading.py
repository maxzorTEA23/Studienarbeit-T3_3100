# Hauptprogramm mit Threading
# Import Bibliotheken
import snap7
import time
import threading
from snap7.util import get_bool, set_bool, get_int
# Aufruf Schreib und Lese Funktionen
from Einlagern_CSV import Einlesen_CSV
from Auslagern import Auslagern
from Scanner import Scanner, close_scanner 

print("import")

# Verbindung zur SPS aufbauen
# plc = snap7.client.Client()
# plc.connect("192.168.0.20", 0, 1)

# Locks für Thread-sichere SPS-Zugriffe
plc_lock = threading.Lock()

# Event für kontrolliertes Stoppen
stop_event = threading.Event()

# Initialisierung
# data_quittung = plc.db_read(41, 28, 1)
# print("1")
# print(data_quittung)
# print("2")
# set_bool(data_quittung, 0, 1, False)


def thread_einlagern():
    """Thread zur Überwachung und Verarbeitung von Einlagerungsereignissen."""
    print("\n[Thread EINLAGERN] Gestartet!")
    letzter_zustand = False

    while not stop_event.is_set():
        try:
            print("[Thread EINLAGERN] Schleife läuft...")
            # with plc_lock:
            #     data_lesen = plc.db_read(41, 28, 1)
            #     einlagerung_erfolgt = get_bool(data_lesen, 0, 0)
            #     umlagerung_erfolgt = get_bool(data_lesen, 0, 1)
            #
            # if (einlagerung_erfolgt and not letzter_zustand) or (umlagerung_erfolgt and not letzter_zustand):
            #     print("[Einlagern] Neuer Prozess erkannt")
            #     Einlesen_CSV(plc)
            #
            #     with plc_lock:
            #         data_quittung = plc.db_read(41, 28, 1)
            #         if einlagerung_erfolgt:
            #             set_bool(data_quittung, 0, 0, True)
            #         if umlagerung_erfolgt:
            #             set_bool(data_quittung, 0, 1, True)
            #         plc.db_write(41, 28, data_quittung)
            #
            #     time.sleep(0.2)
            #
            #     with plc_lock:
            #         data_quittung = plc.db_read(41, 28, 1)
            #         if einlagerung_erfolgt:
            #             set_bool(data_quittung, 0, 0, False)
            #         if umlagerung_erfolgt:
            #             set_bool(data_quittung, 0, 1, False)
            #         plc.db_write(41, 28, data_quittung)
            #
            #     print("[Einlagern] Prozess abgeschlossen")
            #
            # letzter_zustand = einlagerung_erfolgt or umlagerung_erfolgt
            time.sleep(1)

        except Exception as e:
            print(f"[Einlagern] Fehler: {e}")
            time.sleep(1)


def thread_auslagern():
    """Thread zur Verarbeitung des Auslagerungsprozesses mittels Scanner."""
    print("\n[Thread AUSLAGERN] Gestartet!")
    while not stop_event.is_set():
        try:
            print("[Thread AUSLAGERN] Schleife läuft...")
            code_scanner = Scanner()

            # if code_scanner:
            #     print(f"[Auslagern] Barcode gescannt: {code_scanner}")
            #     Auslagern(plc, code_scanner)
            #
            #     with plc_lock:
            #         print("[Auslagern] Vor:", list(plc.db_read(41, 4, 1)))
            #         data_uebernommen = plc.db_read(41, 4, 1)
            #         set_bool(data_uebernommen, 0, 0, True)
            #         plc.db_write(41, 4, data_uebernommen)
            #         print("[Auslagern] Nach:", list(plc.db_read(41, 4, 1)))
            #
            #     time.sleep(2)
            #
            #     # Warten bis SPS den Auslagerungsauftrag bestätigt
            #     with plc_lock:
            #         print("[Auslagern] 2s später:", list(plc.db_read(41, 4, 1)))
            #         while not stop_event.is_set() and get_int(plc.db_read(19, 26, 2), 0) != 9:
            #             time.sleep(0.05)
            #         
            #         if not stop_event.is_set():
            #             data_uebernommen = plc.db_read(41, 4, 1)
            #             set_bool(data_uebernommen, 0, 0, False)
            #             plc.db_write(41, 4, data_uebernommen)
            #             print("[Auslagern] SPS Fertig")

            time.sleep(1)

        except Exception as e:
            print(f"[Auslagern] Fehler: {e}")
            time.sleep(1)


try:
    print("Starte Threads...")
    t_einlagern = threading.Thread(target=thread_einlagern, daemon=False)
    t_auslagern = threading.Thread(target=thread_auslagern, daemon=False)

    t_einlagern.start()
    t_auslagern.start()

    print("Threads laufen. Drücke Ctrl+C zum Beenden.")
    while True:
        time.sleep(1)

except KeyboardInterrupt:
    print("\nBeenden durch Benutzer...")
    stop_event.set()
    t_einlagern.join(timeout=5)
    t_auslagern.join(timeout=5)
    print("Threads gestoppt")

finally:
    close_scanner()
    # plc.disconnect()
    print("Verbindung getrennt")




