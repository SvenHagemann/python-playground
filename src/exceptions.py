resource = None

try:
    resource = open("daten.txt", "r", encoding="utf-8")
    # Arbeiten mit der Ressource
    
    ergebnis = 10 / 0
except ZeroDivisionError:
    print("Fehler: Division durch Null ist nicht erlaubt.")
except TypeError:
    print("Fehler: Ungültiger Datentyp für die Division.")
except Exception as e:
    print(f"Ein unerwarteter Fehler ist aufgetreten: {e}")
else:
    print(f"Ergebnis: {ergebnis}")
finally:
    if resource is not None:
        resource.close()
        print("Ressource wurde sauber freigegeben.")


# besser:
# "with" schließt die Datei automatisch, auch bei Fehlern. Das ist meist sauberer als manuelles "close()".
try:
    with open("daten.txt", "r", encoding="utf-8") as datei:
        content = datei.read()
        print(content)
except FileNotFoundError:
    print("Datei nicht gefunden.")
    

####### Exception selber werfen #####################################################################################################################

x = 10

if x <= 10:
    raise ValueError("x muss größer als 10 sein.")