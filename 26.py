"""
Autors: [Bernhards]
Datums: [02.12.2026]
Mērķis: Savākt datus dueļa spēlei - varoņa vārdu, uzbrukuma spēku un veiksmes koeficientu.
"""

vards = input("Ievadi varoņa vārdu: ")
speks = int(input("Uzbrukuma spēks: "))
veiksme = float(input("Veiksmes koeficients: "))

# Aprēķina varoņa kopējo punktu skaitu, izmantojot spēku, veiksmi un bāzes bonusu
rezultats = (speks ** 2) * veiksme + 10
print(f"{vards} duelī iegūst {rezultats:.1f} punktus!")