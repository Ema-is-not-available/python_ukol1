# TŘÍDA LOCALITY
# Reprezentuje lokalitu (obec nebo katastr), kde se nemovitost nachází
# Atributy:
# - name: název lokality
# - locality_coefficient: místní koeficient používaný při výpočtu daně
class Locality:
    def __init__(self, name, locality_coefficient):
        self.name = name # uložíme název lokality
        self.locality_coefficient = locality_coefficient  # uložíme místní koeficient


# TŘÍDA PROPERTY
# Rodičovská třída pro všechny nemovitosti
# Atribut:
# - locality: objekt třídy Locality, kde se nemovitost nachází
class Property:
    def __init__(self, locality):
        self.locality = locality


# TŘÍDA ESTATE (POZEMEK)
# Potomek třídy Property
# Atributy:
# - estate_type: typ pozemku ("land", "building site", "forrest", "garden")
# - area: plocha pozemku v m²
# Metoda:
# - calculate_tax(): spočítá výši daně z pozemku a vrátí celé číslo (zaokrouhleno nahoru)
from math import ceil

class Estate(Property):
     # Koeficienty podle typu pozemku
    coefficients = {
        "land": 0.85, "building site": 9, "forrest": 0.35, "garden": 2
    }

    def __init__(self, locality, estate_type, area):
        super().__init__(locality)   # zavoláme konstruktor rodiče a uložíme lokalitu
        self.estate_type = estate_type
        self.area = area

    def calculate_tax(self):
        # Základní výpočet daně: plocha * koeficient typu * koeficient lokality
        base_coef = Estate.coefficients[self.estate_type] # koeficient podle typu
        tax = self.area * base_coef * self.locality.locality_coefficient
        return ceil(tax)  # zaokrouhlení nahoru na celé číslo
    
class Residence(Property):
    def __init__(self, locality, area, commercial):
        # Zavoláme konstruktor třídy Property, aby se uložila lokalita
        super().__init__(locality)
        
        # Vlastní atributy Residence
        self.area = area                  # Podlahová plocha
        self.commercial = commercial      # True = komerční prostor, False = byt/dům

    def calculate_tax(self):
        # Základní výpočet daně: plocha * místní koeficient * 15
        tax = self.area * self.locality.locality_coefficient * 15
        
        # Pokud jde o komerční nemovitost, daň se násobí 2
        if self.commercial:
            tax *= 2
        
        # Vracíme výslednou daň jako číslo
        return tax

# TESTOVÁNÍ PROGRAMU
# Lokalita Manětín s koeficientem 0.8
manetin = Locality("Manětín", 0.8)

# Lokalita Brno s koeficientem 3
brno = Locality("Brno", 3)


# 1) Zemědělský pozemek 900 m² v Manětíně
# Očekávaná daň: 900 * 0.85 * 0.8 = 612

estate_1 = Estate(manetin, "land", 900)
print("Daň z pozemku:", estate_1.calculate_tax())   # mělo by být 612



# 2) Dům 120 m² v Manětíně
# Očekávaná daň: 120 * 0.8 * 15 = 1440

house = Residence(manetin, 120, False)  
print("Daň z domu:", house.calculate_tax())         # 1440



# 3) Kancelář 90 m² v Brně (komerční)
# Očekávaná daň: 90 * 3 * 15 * 2 = 8100

office = Residence(brno, 90, True)  
print("Daň z kanceláře:", office.calculate_tax())   # 8100
