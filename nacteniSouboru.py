lines = [] #seznam do ktereho si budu ukladat jednotlive řádky
with open ("mereni.txt", encoding="utf-8") as file: #with znamena otevreni souboru dočasně a jeho uzavreni #po nacteni
   for line in file:
    lines.append(line)
print(lines)