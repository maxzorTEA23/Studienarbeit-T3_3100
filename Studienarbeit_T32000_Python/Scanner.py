import serial
import time

class ScannerDevice:
    """Wrapper-Klasse für fehlertolerante Scanner-Verbindung."""
    
    def __init__(self, port='COM3', baudrate=19200, timeout=1):
        self.port = port
        self.baudrate = baudrate
        self.timeout = timeout
        self.ser = None
        self.connected = False
        self._connect()
    
    def _connect(self):
        """Verbindet mit dem Scanner-Port."""
        try:
            print(f"[Scanner] Versuche zu verbinden: {self.port} mit {self.baudrate} Baud...")
            self.ser = serial.Serial(
                port=self.port,
                baudrate=self.baudrate,
                timeout=self.timeout
            )
            self.connected = True
            print(f"[Scanner] ✓ Verbindung erfolgreich offen")
            print(f"[Scanner] is_open: {self.ser.is_open}")
            print(f"[Scanner] Port: {self.ser.port}")
            print(f"[Scanner] Baudrate: {self.ser.baudrate}")
            time.sleep(0.5)
            print("[Scanner] Sende LON-Kommando...")
            bytes_written = self.ser.write(b'LON\r')
            print(f"[Scanner] {bytes_written} Bytes geschrieben, warte auf Antwort...")
            time.sleep(0.2)
            # Versuche Antwort zu lesen
            if self.ser.in_waiting > 0:
                response = self.ser.readline().decode('latin-1', errors='ignore')
                print(f"[Scanner] Antwort: {response}")
        except serial.SerialException as e:
            self.connected = False
            print(f"[Scanner] ✗ SerialException: {e}")
            print(f"[Scanner] Verfügbare Ports: {self._list_ports()}")
        except Exception as e:
            self.connected = False
            print(f"[Scanner] ✗ Unerwarteter Fehler: {type(e).__name__}: {e}")
    
    def _list_ports(self):
        """Listet verfügbare serielle Ports auf."""
        try:
            from serial.tools import list_ports
            return [p.device for p in list_ports.comports()]
        except:
            return "Nicht ermittelbar"
    
    def read_scan(self):
        """Liest Scan-Daten vom Scanner."""
        if not self.connected or self.ser is None:
            print("[Scanner] Nicht verbunden!")
            return None
        
        try:
            while True:
                data = self.ser.readline().decode('latin-1', errors='ignore').strip()
                if data:
                    print(f"[Scanner] Rohdaten: {data}")
                    # Extrahiere nur Ziffern
                    digits = ''.join(c for c in data if c.isdigit())
                    if digits:
                        print(f"[Scanner] Gescannt: {digits}")
                        return digits
        except Exception as e:
            print(f"[Scanner] Lesefehler: {e}")
            self.connected = False
            return None
    
    def close(self):
        """Schließt die Verbindung."""
        if self.ser and self.ser.is_open:
            self.ser.close()
            print("[Scanner] Verbindung geschlossen")

# Globale Scanner-Instanz
_scanner_instance = None

def get_scanner():
    """Gibt die globale Scanner-Instanz zurück."""
    global _scanner_instance
    if _scanner_instance is None:
        _scanner_instance = ScannerDevice(port='COM11')
    return _scanner_instance

def Scanner():
    """Kompatibilitätsfunktion - liest von der globalen Scanner-Instanz."""
    scanner = get_scanner()
    return scanner.read_scan()

def close_scanner():
    """Schließt die Scanner-Verbindung."""
    global _scanner_instance
    if _scanner_instance:
        _scanner_instance.close()
        _scanner_instance = None

