class Grandfather:
    def skill(self):
        print("Reading current affairs")

class Father:
    def Fatherskill(self):
        print("Making money")

class Son(Father, Grandfather):
    def Sonskill(self):
        print("Watching reels\nstudying\n")

son = Son()

son.Sonskill()
son.Fatherskill()
son.skill()