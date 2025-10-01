"""
3. Egyszerű jelszókérés
Készíts egy programot, amely egy előre meghatározott jelszót vár el a felhasználótól. A program addig kérdez, amíg a helyes jelszót meg nem adják.
Ha eltalálja a jelszót, jelenjen meg egy üzenet, hogy „Sikeres belépés”.
"""
folytatja = True
while folytatja:
        valasz = input("Add meg a jelszót: ")
        if valasz == "123":
            folytatja = False
print("Bejutottál.")
