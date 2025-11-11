import random

class Jatekos:
    def __init__(self, nev:str,hely:int):
        self.nev=nev
        self.eletpont=3+random.randint(1, 6)
        self.hely=hely

    def set_hely(self):     
        """setter - amivel az adattagok értékét beállítjuk"""
        self.hely=random.randint(0, 2)


    def set_eletpont(self, ertek):
        """setter"""
        self.eletpont=self.eletpont-ertek
        """ellenőrzözzen módosítjuk az adatot"""
        if self.eletpont<0:
            self.eletpont=0
