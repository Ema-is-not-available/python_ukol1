#seznam pohybu
pohyby = [1200, -250, -800, 540, 721, -613, -222]

#Vypište v pořadí třetí pohyb z uvedeného seznamu.
print(pohyby[2])

#Vypište všechny pohyby kromě prvních dvou.
print(pohyby[2:])

#Vypište kolik je všech pohybů dohromady.
print(len(pohyby))

#Pomocí volání vhodných funkcí vypište nejvyšší a nejnižší pohyb.
print(max(pohyby))
print(min(pohyby))

#Spočítejte celkový přírůstek na účtu za dané období. Pozor, že přírůstek může vyjít i záporný.
print(sum(pohyby))

#Mějme proměnnou s, ve které předpokládáme uložený nějaký seznam. Sestavte v výraz (vzoreček), který spočítá průměrnou hodnotu v takovém seznamu. Otestujte jej na seznamech různých délek.
s = [1, 2, 3, 4, 5, 6, 7, 8, 9]
v = sum(s)/len(s) #součet všech prvku v seznamu děleno délkou seznamu
print(v)

#Postupujte obdobně jako v úložce Průměr, ale tentokrát sestavte výraz pro výpočet rozpětí, tedy rozdílu mezi minimální a maximální hodnotou.
s = [1, 2, 3, 4, 5, 6, 7, 8, 9]
v = max(s) - min(s)
print(v)

print('po ut st čt pá'.split(' '))
print('+'.join(['1', '2', '3', '4']))

#Uložte si do proměnné jmeno svoje jméno. Pomocí volání vhodných metod jej převeďte nejdříve na malá písmena a poté na velká písmena.
jmeno = "Ema"
print(jmeno.lower())
print(jmeno.upper())

#Mějme seznam celých čísel zadaných jako text. Potřebujeme k třetímu číslu v seznamu přičíst 4.
hodnoty = ['12', '1', '7', '-11']
treti_hodnota = hodnoty[2]
treti_hodnota = int(treti_hodnota)
vysledek = treti_hodnota + 4
vysledek = str(vysledek)
hodnoty[2] = vysledek
print(hodnoty)

#Máme obdobné zadání jako v předchozím cvičení, avšak tentokrát máme čísla zadána nikoliv v seznamu, ale v řetězci oddělená mezerou, K poslednímu číslu v seznamu chceme přičíst 0.25. Určitě se vám budou hodit metody split a join.
hodnoty = '12.1 1.68 7.45 -11.51'
hodnoty = hodnoty.split(" ")
print(hodnoty)

posledni_cislo = float(hodnoty[3])
vysledek = posledni_cislo + 0.25
print(vysledek)

vysledek = str(vysledek)
hodnoty[3] = vysledek # spravnejsi je použít -1, je to vždy posledni prvek bez ohledu na delku seznamu
vysledek_hodnoty = " ".join(hodnoty)
print(vysledek_hodnoty)

#Napište program, který dostane na vstupu desetinné číslo a na výstup napíše toto číslo zaokrouhlené nejdříve nahoru, potom dolů a potom běžným Pythonovským zaokrouhlováním.
import math

number = input("Zadej číslo: ")
number = float(number)
print(math.ceil(number))
print(math.floor(number))
print(round(number))
