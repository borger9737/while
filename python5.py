szam = int(input("Adj meg egy páros számot:"))

while szam % 2 == 1:
    print("Ez nem páros szám!")
    szam = int(input("Adj meg egy páros számot:"))

print("A választott szám:", szam)