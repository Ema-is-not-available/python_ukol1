from faker import Faker

fake = Faker(["cs_CZ", "it_IT" ]) # vícejazyčná jména
fake.name() # vytvori se jmeno ale nevypise se
print(fake.name())

fake.address()
print(fake.address())
print(fake.text())

fake = Faker ("cs_CZ") #generovani jednojazyčného jména
for _ in range(10): # funkce range bude opakovat cyklus 10x, podtržítko je proměnná
    print(fake.name())

for _ in range(10):
  print(fake.name_female())
  print(fake.address())