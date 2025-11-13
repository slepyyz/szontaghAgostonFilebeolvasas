class Stadion:
    def __init__(self,nev:str,varos:str,csapatokSzama:int,elso:str,utolso:str):
        self.nev=nev
        self.varos=varos
        self.csapatokSzama= csapatokSzama
        self.elso=elso
        self.utolso=utolso

    def __str__(self):
        stadion=f"{self.nev} {self.varos} {self.csapatokSzama} {self.elso} {self.utolso}"
        return stadion