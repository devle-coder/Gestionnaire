import random
import string

from Eleves.eleve import Eleve
from database.database import Database, RepotStudents, RepotProfs, RepotPersonnels, Classes, Matieres


class Service:

    __tablename__ = 'Service'

    def __init__(self, db=None):
        if db is None:
            self.base = Database()
        else:
            self.base = db
    @staticmethod
    def __checker__(objet):
        if objet.__tablename__ == 'Personnels':
            return 1

        elif objet.__tablename__ == 'Professeurs':
            return 2

        elif objet.__tablename__ == 'Eleves':
            return 3

        else: return 0

    @staticmethod
    def verifie_les_informations_des_eleves(objet) -> bool:
        objet = objet.to_dict()
        nom = objet.get('nom', '')
        prenom = objet.get('prenom', '')
        age = objet.get('age', 0)
        if not isinstance(nom, str)\
                or not isinstance(prenom, str)\
                or not isinstance(age, int):
            return False
        elif len(nom) < 3 or len(prenom) < 3:
            return False
        return True


    @staticmethod
    def __verifie_les_informations_du_personnels__(objet) ->bool:
        objet = objet.to_dict()
        nom = objet.get('nom', '')
        prenom = objet.get('prenom', '')
        age = objet.get('age', 0)
        metier = objet.get('metier', '')
        if not isinstance(nom, str)\
                or not isinstance(prenom, str)\
                or not isinstance(age, int)\
                or not isinstance(metier, str):
            return False
        if len(nom) < 3 or len(prenom) < 3:
            return False
        return True

    def save_personel(self, objet):

        base = RepotPersonnels(self.base)

        if self.__checker__(objet) == 1:
            if self.verifie_les_informations_des_eleves(objet):
                base.save_person(objet)
                return True
            raise ValueError("Information incomplete")
        raise False

    def save_tech(self, objet):

        base = RepotProfs(self.base)
        if self.__checker__(objet) == 2:
            if self.verifie_les_informations_des_eleves(objet):
                base.save_prof(objet)
                return True
            raise ValueError("Information incomplete")
        raise False

    def save_student(self, objet, classe_id):
        base = RepotStudents(self.base)
        if self.__checker__(objet) == 3:
            if self.verifie_les_informations_des_eleves(objet):
                    objet.matricule = self.generer_matricule()
                    base.save_student(objet, classe_id)
                    return True
            raise ValueError("Information incomplete")
        raise False


    def delete_eleve_by_id(self, id):
        base = RepotStudents(self.base)
        return base.delete_student(int(id))



    def get_eleves(self):
        base = RepotStudents(self.base)
        return base.get_all_students



    def get_eleve_by_id(self, id):
        base = RepotStudents(self.base)
        return base.get_student_by_id(int(id))


    def get_profs(self):
        base = RepotProfs(self.base)
        return base.get_all_profs()

    def get_prof_by_id(self, id):
        base = RepotProfs(self.base)
        return base.get_prof_by_id(int(id))

    def delete_prof_by_id(self, id):
        base = RepotProfs(self.base)
        return base.delete_prof_by_id(int(id))


    def get_personnels(self):
        base = RepotPersonnels(self.base)
        return base.get_all_persons()

    def get_personnel_by_id(self, id):
        base = RepotPersonnels(self.base)
        return base.get_person_by_id(int(id))

    def delete_personnel_by_id(self, id):
        base = RepotPersonnels(self.base)
        return base.delete_personnel_by_id(int(id))

    def get_classes(self):
        base = Classes(self.base)
        return base.get_all_classes()

    def get_classe_id_by_nom(self, nom):
        base = Classes(self.base)
        return [i[0] for i in base.get_classe_id_by_nom(nom)]

    def get_classe_nom_by_id(self, id : int):
        base = Classes(self.base)
        return [i for i in base.get_classe_nom_by_id(int(id))]


    def get_matieres(self):
        base = Matieres(self.base)
        return base.get_all_matiere()

    def get_matricule(self):
        base = RepotStudents(self.base)
        return [i[0] for i in base.get_matricule() if i[0] is not None ]


    def generer_matricule(self):
        listes_des_mat = self.get_matricule()
        n = 0
        k = 3
        while True:
            lettres = random.choices(string.ascii_uppercase, k=k)
            code = ''.join(lettres) + str(random.randint(1000, 9999))
            n += 1
            if code not in listes_des_mat:
                return code
            if n == 100:
                k += 1
                n = 0


if __name__ == '__main__':
    el = Eleve('sal', 'aline', 33)
    ser = Service()
    print(el.to_dict())
    print(ser.save_student(el, 1))



