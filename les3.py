#stap1 de class student weer dus de bouwtekening
class Student:
    #__init__ draait automatisch als je een student maakt
    def __init__(self, naam, leeftijd):
        self.naam = naam #elk student krijgt zijn eigen naam
        self.leeftijd = leeftijd #elk leeftijd eigen leeftijd

#stap 5 methode die checkt of het object de student dus 18 jaar
#of ouder is geeft treu waar of false niet waar terug
    def is_volwassen(self):
        return self.leeftijd >= 18

#stap 6 drie student objecten maken
#zelfde bouwtekening maar elk object heeft eigen gegevens
student1 = Student("hermanos", 18)
student2 = Student("jelle", 17)
student3 = Student("sander", 19)

#stap 7 de studenten in een lijst zetten dus de klassenlijst
studenten = [student1, student2, student3]

# Stap 8 (deel 1): een teller die begint op 0
aantal_volwassen = 0

#stap 9 met een for loop door de lijst lopen
#sutdent is een tijdelijke variabele die elk object in de lijst krijgtfor student in studenten:
for student in studenten:
    print(student.naam, student.leeftijd) #stap 10 print de naam en leeftijd van de student
    if student.is_volwassen():
        aantal_volwassen += 1 #stap 11 als de student volwassen is dan tel 1 bij de teller op
    else:
        print(student.naam, "is nog geen 18 jaar") #stap 12 anders print dat de student nog geen 18 is

#stap 10  na de loop het totaal printen
print("Aantal volwassen studenten:", aantal_volwassen)





