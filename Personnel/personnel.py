from Administration.enregistrement import Ecole

class Personnels(Ecole):
    __tablename__ = 'Personnels'

    def __init__(self, nom, prenom, age, metier, salary:float | int) -> None:
        self.salary = salary
        super().__init__(nom, prenom, age, metier)

    def __str__(self):
        return f"Nom: {self.nom}  Prenom: {self.prenom}  Age: {self.age}  Metier: {self.metier}"

    def to_dict(self) :
        data = super().to_dict()
        data['Salaire'] = self.salary
        return data

if __name__ == '__main__':
    personnels = Personnels('ali','issa',22,"main-d'œuvre", 12200)
    print(personnels)
    print(personnels.to_dict())
    
    
