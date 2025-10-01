"""
4. Számok faktoriálisa
Számold ki egy adott szám faktoriálisát! A számot a felhasználótól kérd be!

Pl. Ha az adott szám 5, a faktoriálisa: 5! = 5 × 4 × 3 × 2 × 1 = 120
Itt elegendő csak az eredményt megadnod!
"""
eredmeny = 1
szam = int(input("Addj meg egy számot: "))
for i in range(1, szam+1):
    eredmeny *= i
print(eredmeny)