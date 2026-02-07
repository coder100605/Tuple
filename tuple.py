## 1.
giorni = ("lun", "mar", "mer", "gio")
print(giorni[0])
print(giorni[-1])

for i in giorni:
    print(f"{i}")

## 2.
x =(5,)
print(type(x))

x = (5)
print(type(x))

## 3.
colori = ("rosso", "blu", "rosso", "giallo")
print(colori.count("rosso"))

## 4.
colori = ("verde", "viola", "blu")
print(f"Il primo colore è il {colori[0]} e l'ultimo è il {colori[-1]}")
print(f"Il colore {colori[1]} compare {colori.count("viola")}")
