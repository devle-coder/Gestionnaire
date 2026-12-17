import sqlite3
import os
from sqlite3 import Error

from  Eleves.eleve import Eleve
from Personnel.personnel import Personnels
from Prof.professeurs import Professeurs

CURRENT_DIR = os.path.dirname(os.path.realpath(__file__))
DIR_PATH = os.path.join(CURRENT_DIR, '../data/DATABASE.db')


class Database:
    __tablename__ = 'DATABASE'
    def __init__(self, db_path=DIR_PATH):
        self.db_path = db_path
        self.conn = None

    def __enter__(self):
        self.conn = sqlite3.connect(self.db_path)
        return self


    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.conn:
            self.conn.close()



class RepotStudents:
    __tablename__ = 'RepotStudents'
    def __init__(self, db: Database):
        self.db = db

    def __create_table__(self):
        query = """
                 CREATE TABLE IF NOT EXISTS Students (
                 id INTEGER PRIMARY KEY AUTOINCREMENT,
                 nom VARCHAR(100) NOT NULL,
                 prenom VARCHAR(100) NOT NULL,
                 age INTEGER not NULL,
                 classe_id INTEGER NOT NULL,
                 matricule VARCHAR(50) NOT NULL UNIQUE,
                 FOREIGN KEY (classe_id) REFERENCES classes(classe_id)
         );
        """

        with self.db as db:
            try:
                db.conn.execute("""PRAGMA foreign_keys = ON;""")
                db.conn.execute(query)
                db.conn.commit()
                return True
            except Error as e :
                return str(e)



    def save_student(self,student, classe_id) :
        infos = (student.nom, student.prenom, student.age, student.matricule , classe_id)

        query = """
                INSERT INTO Students (nom, prenom, age, matricule, classe_id) VALUES (?,?,?,?,?)
        """
        if self.__create_table__():
            with self.db as db:
                try:
                    db.conn.execute(query, infos)
                    db.conn.commit()
                    return True
                except Error as e:
                    return str(e)
        return False


    def get_student_nom(self, nom : str):
        query = """SELECT * FROM Students WHERE nom == ?
         """
        with self.db as db:
            try:
                data = db.conn.execute(query, (nom,)).fetchall()
                return data
            except Error as e :
                return str(e)



    def get_student_by_id(self, id : int):
        query = f"""SELECT * FROM Students WHERE id == ?
                 """
        with self.db as db:
            try:
                data = db.conn.execute(query, (id,)).fetchall()
                return data
            except Error as e:
                return str(e)

    @property
    def get_all_students(self):
        query = f"""SELECT * FROM Students"""

        with self.db as db:
            try:
                return db.conn.execute(query).fetchall()
            except Error as e :
                return str(e)


    def delete_student(self, id : int):
        query = f"""DELETE FROM Students WHERE id == ?
                         """
        with self.db as db:
            try:
                db.conn.execute(query, (id,))
                db.conn.commit()
                return True
            except Error as e:
                return str(e)


class RepotProfs:
    __tablename__ = 'Professeurs'

    def __init__(self, db : Database):
        self.db = db


    def __create_table__(self):
        query = """
                create table Professeurs(
                    id INTEGER primary key autoincrement,
                    nom VARCHAR(150) not null,
                    prenom VARCHAR(150) not null,
                    age INTEGER not null,
                    matricule VARCHAR(30) NOT NULL UNIQUE 
                    
                );
    """
        with self.db as db:
            try:
                db.conn.execute("""PRAGMA foreign_keys = ON;""")
                db.conn.execute(query)
                db.conn.commit()
                return True
            except Error as e:
                return str(e)



    def save_prof(self, profs):
        data ={
            'nom' : profs.nom,
            'prenom' : profs.prenom,
            'age' : profs.age
        }

        query = """
            INSERT INTO Professeurs (nom, prenom, age) VALUES (:nom, :prenom, :age)
        """
        if self.__create_table__():
            with self.db as db:
                try:
                    db.conn.execute(query, data)
                    db.conn.commit()
                    return True
                except Error as e :
                    return str(e)
        return False


    def get_prof_by_nom(self, nom : str) :
        query = """SELECT * FROM Professeurs WHERE nom == ?
                 """
        with self.db as db:
            try:
                data = db.conn.execute(query, (nom,)).fetchall()
                return data
            except Error as e:
                return str(e)



    def get_prof_by_id(self, id : int) :
        query = """SELECT * FROM Professeurs WHERE id == ?
                         """
        with self.db as db:
            try:
                data = db.conn.execute(query, (id,)).fetchall()
                return data
            except Error as e:
                return str(e)



    def get_all_profs(self) :
        query = """SELECT * FROM Professeurs
                        """
        self.__create_table__()
        with self.db as db:
            try:
                data = db.conn.execute(query).fetchall()
                return data
            except Error as e:
                return str(e)

    def delete_prof_by_id(self, id) :
        query = f"""DELETE FROM Professeurs WHERE id == ?
                                 """
        with self.db as db:
            try:
                db.conn.execute(query, (id,))
                db.conn.commit()
                return True
            except Error as e:
                return str(e)


class Classes:
    __tablename__ = 'Classes'
    def __init__(self, db : Database):
        self.db = db

    def __create_table__(self):
        query = """
        
            CREATE TABLE IF NOT EXISTS classes (
            classe_id INTEGER PRIMARY KEY AUTOINCREMENT,
            classe_name VARCHAR(100) NOT NULL,
            capacity INTEGER
            );

                """

        with self.db as db:
            try:
                db.conn.execute('PRAGMA foreign_keys = ON;')
                db.conn.execute(query)
                db.conn.commit()
                return True
            except Error as e:
                return str(e)

    def save_classe(self, clase, capatity):
        query = """
                INSERT INTO classes(classe_name, capacity) VALUES (?, ?)
        """
        self.__create_table__()
        with self.db as db:
            try:
                db.conn.execute(query, (clase, capatity))
                db.conn.commit()
                return True
            except Error as e:
                return str(e)

    def get_classe_id_by_nom(self, name : str) :
        query = """SELECT classe_id FROM classes WHERE classe_name == ?"""
        with self.db as db:
            try:
                return db.conn.execute(query, (name,)).fetchall()
            except Error as e:
                return str(e)

    def get_classe_nom_by_id(self, id : int) :
        query = """SELECT classe_name FROM classes WHERE classe_id == ?"""
        with self.db as db:
            try:
                return db.conn.execute(query, (id,)).fetchall()
            except Error as e:
                return str(e)

    def get_all_classes(self) :
        query = """SELECT classe_id, classe_name FROM classes"""
        with self.db as db:
            try:
                return db.conn.execute(query).fetchall()
            except Error as e:
                return str(e)


class Notes:
    __tablename__ = 'notes'
    def __init__(self, db : Database):
        self.db = db

    def __create_table__(self):
        qury = """
                    CREATE TABLE IF NOT EXISTS notes (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    subject_id integer,
                    note REAL NOT NULL,
                    student_id INTEGER not NULL,
                    semester_id INTEGER NOT NULL,
                    FOREIGN KEY (semester_id) REFERENCES semesters(id),
                    FOREIGN KEY (student_id) REFERENCES student_id(id) on delete cascade,
                    FOREIGN KEY (subject_id) REFERENCES subjects(id) 
        );
        
           
        
        """
        with self.db as db:
            try:
                db.conn.execute("""PRAGMA foreign_keys = ON;""")
                db.conn.execute(qury)
                db.conn.commit()
                return True
            except Error as e:
                return str(e)

    def save_note(self,subject_id, note, student_id, semester_id):
        query = """
        INSERT INTO notes (subject_id, note, student_id, semester_id) VALUES (?, ?, ?, ?)
        """
        if self.__create_table__():
            with self.db as db:
                try:
                    db.conn.execute(query, (subject_id, note, student_id, semester_id))
                    db.conn.commit()
                    return True
                except Error as e:
                    return str(e)
        return False


class Matieres:
    __tablename__ = 'matieres'
    def __init__(self, db : Database):
        self.db = db

    def __create_table__(self):
        query = """
        
             CREATE TABLE IF NOT EXISTS subjects (
             id INTEGER PRIMARY KEY AUTOINCREMENT,
             nom VARCHAR(100)
        );
        """
        with self.db as db:
            try:
                db.conn.execute("""PRAGMA foreign_keys = ON;""")
                db.conn.execute(query)
                db.conn.commit()
                return True
            except Error as e:
                return str(e)

    def save_matiere(self,matiere_nom):
        query = """
                    INSERT INTO subjects(nom) VALUES (?)
        """
        self.__create_table__()
        with self.db as db:
            try:
                db.conn.execute(query, (matiere_nom,))
                db.conn.commit()
                return True
            except ValueError as e:
                return str(e)

    def get_all_matiere(self):
        query = """SELECT id, nom FROM subjects"""
        with self.db as db:
            try:
                return db.conn.execute(query).fetchall()
            except Error as e:
                return str(e)



class RepotPersonnels:
    __tablename__ = 'Personnels'
    def __init__(self, db : Database):
        self.db = db

    def __create_table__(self):
        query = """CREATE TABLE IF NOT exists Personnels (
                    id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
                    nom TEXT NOT NULL,
                    prenom TEXT NOT NULL,
                    age INTEGER NOT NULL,
                    metier TEXT NOT NULL,
                    salaire REAL NOT NULL
                    date_embauche datetime default (CURRENT_TIMESTAMP)
                    
                    );
    """
        with self.db as db:
            try:
                db.conn.execute(query)
                db.conn.commit()
                return True
            except Error as e:
                return str(e)

    def save_person(self, person):
        data =(person.nom, person.prenom, person.age, person.metier, person.salary)
        query = """
                INSERT INTO Personnels (nom, prenom, age, metier, salaire) VALUES (?, ?, ?, ?, ?)     
        """
        self.__create_table__()
        with self.db as db:
            try:
                db.conn.execute(query, data)
                db.conn.commit()
                return True
            except Error as e:
                return str(e)

    def get_person_nom(self, nom) :
        query = """SELECT * FROM Personnels WHERE nom == ?
                         """
        with self.db as db:
            try:
                data = db.conn.execute(query, (nom,)).fetchall()
                return data
            except Error as e:
                return str(e)

    def get_person_by_id(self, id) :
        query = """SELECT * FROM Personnels WHERE id == ?
                         """
        with self.db as db:
            try:
                data = db.conn.execute(query, (id,)).fetchall()
                return data
            except Error as e:
                return str(e)

    def get_all_persons(self) :
        query = """SELECT * FROM Personnels 
                         """
        self.__create_table__()
        with self.db as db:
            try:
                data = db.conn.execute(query).fetchall()
                return data
            except Error as e:
                return str(e)

    def delete_personnel_by_id(self, id) :
        query = """
                DELETE FROM Personnels WHERE id == ?
                """
        with self.db as db:
            try:
                db.conn.execute(query, (id,)).fetchone()
                db.conn.commit()
                return True
            except Error as e:
                return str(e)



class RepotSemester:
    __tablename__ = 'Semester'
    def __init__(self, db: Database):
        self.db = db

    def __create_table__(self):
        query = """
                CREATE TABLE IF NOT EXISTS semesters (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                code VARCHAR(50) not null,
                libelle VARCHAR(50),
                date_start datetime DEFAULT CURRENT_TIMESTAMP,
                date_end datetime,
                CHECK (date_end > date_start)
                );
           """
        with self.db as db:
            try:
                db.conn.execute(query)
                db.conn.commit()
                return True
            except Error as e:
                return str(e)

    def save_semester(self, code, libelle, date_end):
        query = """
        insert into semesters ( code, libelle, date_end) values (?,?,?)
        """

        self.__create_table__()
        with self.db as db:
            try:
                db.conn.execute(query, (code, libelle, date_end))
                db.conn.commit()
                return True
            except Error as e:
                return str(e)


class Profs_Subjects_Classes:
    __tablename__ = 'Profs_subjects_classes'
    def __init__(self, db: Database):
        self.db = db

    def __create_table__(self):
        query = """
                 CREATE TABLE IF NOT EXISTS profs_subjects_classes (
                 prof_id INTEGER,
                 subject_id INTEGER,
                 classe_id INTEGER,
                 PRIMARY KEY (prof_id, subject_id, classe_id),
                 FOREIGN KEY (prof_id) REFERENCES profs(id),
                 FOREIGN KEY (subject_id) REFERENCES subjects(id)
                 FOREIGN KEY (classe_id) REFERENCES classes(id)
);
           """
        with self.db as db:
            try:
                db.conn.execute(query)
                db.conn.commit()
                return True
            except Error as e:
                return str(e)

    def save_profs_subjects_classes(self, prof_id : int, subject_id : int, classe_id : int):
        query = """
        insert into profs_subjects_classes ( prof_id, subject_id, classe_id) values (?,?,?)
        """

        self.__create_table__()
        with self.db as db:
            try:
                db.conn.execute(query, (prof_id, subject_id, classe_id))
                db.conn.commit()
                return True
            except Error as e:
                return str(e)


class Views:
    def __init__(self, db : Database):
        self.db = db

    def create_student_views(self):
        query = """
                create view if not exists student_view as
                select s.id, s.nom, s.prenom, s.age, cl.classe_name from Students s
                join classes cl on s.classe_id = cl.classe_id;
                """
        query1 = """
                create view if not exists profs as
                select *
                from Professeurs
                    join classes
                    left join profs_subjects_classes 
                    on profs.id = profs_subjects_classes.prof_id
                    left join subjects
                    on profs_subjects_classes.subject_id = subjects.id
                ;
            
        """
        with self.db as db:
            try:
                db.conn.execute(query)
                db.conn.commit()
            except Error as e:
                return False
    def get_student_table(self):
        query = """
        select * from student_view
        """
        with self.db as db:
            try:
                return db.conn.execute(query).fetchall()
            except Error as e:
                return False


if __name__ == '__main__':
    base =Database()
    repot_stn = RepotStudents(base)
    p = Views(base)
    # print(classes.save_note("Math", 12.9, 2))
    # print(classes.save_note("Science", 10.34, 1))
    # with base as db:
    #     try:
    #         base.conn.execute("DROP TABLE classes")
    #         print("succefully drop table")
    #     except Error as e:
    #         print(str(e))


    eleve = Personnels(nom='Ali',prenom='Ahmed',age=27, metier='nettoyeur', salary=45000)
    eleve2 = Eleve('Diarra', 'ibrahim', 21, 'b1k2',1)
    """
    (1, 10, 1, 1),
    (2, 13.30, 3, 1),
    (3, 18.30, 1, 1),
    (2, 13.30, 3, 1),
    (1, 20, 1, 2),
    (2, 14.10, 3, 2),
    (3, 12.12, 2, 2),
    (2, 14.30, 2, 2)
    """
    print(p.get_student_table())
    print(len([(4, 'Doura', 'Maiga', 14, 'Seconds'), (5, 'ALI', 'ISSA', 32, 'Terminal'), (6, 'mike', 'robber', 22, 'Terminal'), (7, 'kami', 'nice', 20, 'Terminal'), (8, 'kami', 'nice', 20, 'Terminal'), (9, 'kami', 'nice', 20, 'Seconds'), (10, 'rin', 'kagami', 19, 'Terminal'), (11, 'teste 1', 'teste 2', 19, 'Seconds'), (12, 'John', 'Doe', 20, 'Terminal'), (13, 'John', 'Doe', 20, 'Terminal'), (14, 'John', 'Doe', 20, 'Terminal'), (15, 'John', 'Doe', 20, 'Terminal'), (16, 'John', 'Doe', 20, 'Terminal'), (17, 'John', 'Doe', 20, 'Terminal'), (18, 'John', 'Doe', 20, 'Terminal'), (19, 'John', 'Doe', 20, 'Terminal'), (20, 'John', 'Doe', 20, 'Terminal'), (21, 'John', 'Doe', 20, 'Terminal'), (22, 'John', 'Doe', 20, 'Terminal'), (23, 'John', 'Doe', 20, 'Terminal'), (24, 'John', 'Doe', 20, 'Terminal'), (25, 'John', 'Doe', 20, 'Terminal'), (26, 'John', 'Doe', 20, 'Seconds'), (27, 'John', 'Doe', 20, 'Seconds'), (28, 'John', 'Doe', 20, 'Seconds'), (29, 'John', 'Doe', 20, 'Seconds'), (30, 'John', 'Doe', 20, 'Seconds'), (31, 'John', 'Doe', 20, 'Seconds'), (32, 'John', 'Doe', 20, 'Seconds'), (33, 'John', 'Doe', 20, 'Seconds'), (34, 'John', 'Doe', 20, 'Seconds'), (35, 'John', 'Doe', 20, 'Seconds'), (36, 'John', 'Doe', 20, 'Seconds'), (37, 'John', 'Doe', 20, 'Seconds'), (38, 'John', 'Doe', 20, 'Seconds'), (39, 'John', 'Doe', 20, 'Seconds'), (40, 'John', 'Doe', 20, 'Seconds'), (41, 'John', 'Doe', 20, 'Seconds'), (42, 'John', 'Doe', 20, 'Seconds'), (43, 'John', 'Doe', 20, 'Seconds'), (44, 'John', 'Doe', 20, 'Seconds'), (45, 'John', 'Doe', 20, 'Seconds')]))
