import random
szamok = 0
i = 0

print("A 3-mal osztható számok:")

while i < 20:
    szam = random.randint(1, 12)    
    if szam % 3 == 0:
        print(szam)
        szamok += 1
    i += 1

print("Összesen ennyi 3-mal osztható szám volt:", szamok)