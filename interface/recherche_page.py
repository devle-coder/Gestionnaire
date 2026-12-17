from PySide6 import QtCore, QtWidgets
from PySide6.QtCore import QSize, QRect
from PySide6.QtGui import QPixmap, Qt
from PySide6.QtWidgets import (QFileDialog, QLabel, QHBoxLayout, QVBoxLayout, QWidget, QApplication, QPushButton,
                               QLineEdit, QListWidget, QButtonGroup, QRadioButton)

from Services.service import Service
import sys

class RecherchePage(QWidget):
    retour_demande = QtCore.Signal()

    def __init__(self):
        super().__init__()
        self.form = None
        self.radio_eleve = None
        self.radio_prof = None
        self.radio_perso = None
        self.champ_recherche = None
        self.listes_apercu = None
        self.categorie = "Eleve"



        self.setWindowTitle("Recherche")
        self.resize(1080, 700)
        self.setMinimumSize(820, 560)
        self.setup_ui()
        self.connexion()

    def setup_ui(self):
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(32, 28, 32, 28)
        main_layout.setSpacing(20)
        header = QHBoxLayout()
        self.BtnRetour = QPushButton("Retour")
        self.BtnRetour.setObjectName("secondary-button")
        self.BtnRetour.setMinimumWidth(100)
        header.addWidget(self.BtnRetour)
        title_block = QVBoxLayout()
        title = QtWidgets.QLabel("Recherche")
        title.setObjectName("page-title")
        title_block.addWidget(title)
        header.addLayout(title_block)
        header.addStretch()
        main_layout.addLayout(header)

        filter_card = QtWidgets.QFrame()
        filter_card.setObjectName("filter-card")
        filter_layout = QHBoxLayout(filter_card)
        filter_layout.setContentsMargins(18, 14, 18, 14)
        filter_layout.setSpacing(12)
        filter_label = QtWidgets.QLabel("Catégorie")
        filter_label.setObjectName("section-title")
        filter_layout.addWidget(filter_label)

        self.radio_eleve = QRadioButton("Eleve")
        self.radio_prof = QRadioButton("Prof")
        self.radio_perso = QRadioButton("Person")
        self.radio_eleve.setChecked(True)

        self.radio_groupe = QtWidgets.QButtonGroup()


        self.radio_groupe.addButton(self.radio_eleve)
        self.radio_groupe.addButton(self.radio_prof)
        self.radio_groupe.addButton(self.radio_perso)


        for radio in (self.radio_eleve, self.radio_prof, self.radio_perso):
            radio.setMinimumHeight(36)
            filter_layout.addWidget(radio)
        filter_layout.addStretch()
        main_layout.addWidget(filter_card)

        layout_champ = QHBoxLayout()
        layout_champ.setSpacing(18)
        layout_champ.addWidget(self.recherche_champ())
        layout_champ.addWidget(self.affichageInfo())
        main_layout.addLayout(layout_champ, 1)

    def recherche_champ(self):
        card = QWidget()
        card.setObjectName("content-card")
        layout = QVBoxLayout(card)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(12)

        self.champ_recherche = QLineEdit()
        self.champ_recherche.setPlaceholderText("Rechercher par nom ou identifiant…")
        self.champ_recherche.setMinimumHeight(44)

        self.listes_apercu = QListWidget()
        self.listes_apercu.setObjectName("user_list")
        layout.addWidget(self.listes_apercu)
        layout.insertWidget(0, self.champ_recherche)
        return card

    def affichageInfo(self):

        conteneur = QtWidgets.QFrame()
        conteneur.setObjectName("content-card")

        layout = QVBoxLayout(conteneur)
        layout.setContentsMargins(24, 24, 24, 24)
        self.form = QtWidgets.QFormLayout()
        self.form.setHorizontalSpacing(20)
        self.form.setVerticalSpacing(14)
        layout.addLayout(self.form)

        return conteneur

    def get_bt(self, bouton):
        self.categorie = bouton.text()
        self.deletelater(self.form)
        self.filtrer_apercu(self.champ_recherche.text())
        return self.categorie

    def utilisateurs_actifs(self):
        service = Service()
        if self.categorie == "Prof":
            data = service.get_profs()
        elif self.categorie == "Person":
            data = service.get_personnels()
        else:
            data = service.get_eleves()
        if not isinstance(data, list):
            return []
        return data

    def fiche_par_id(self, user_id):
        service = Service()
        if self.categorie == "Prof":
            return service.get_prof_by_id(int(user_id))
        if self.categorie == "Person":
            return service.get_personnel_by_id(int(user_id))
        return service.get_eleve_by_id(int(user_id))

    def nom_classe(self, classe_id):
        try:
            rows = Service().get_classe_nom_by_id(int(classe_id))
        except (TypeError, ValueError):
            return str(classe_id)
        if rows and rows[0]:
            valeur = rows[0]
            return valeur[0] if isinstance(valeur, tuple) else str(valeur)
        return str(classe_id)

    def ligne_vers_champs(self, ligne):
        if self.categorie == "Prof":
            return [
                ("ID", ligne[0]),
                ("Nom", ligne[1]),
                ("Prénom", ligne[2]),
                ("Âge", ligne[3]),
            ]
        if self.categorie == "Person":
            return [
                ("ID", ligne[0]),
                ("Nom", ligne[1]),
                ("Prénom", ligne[2]),
                ("Âge", ligne[3]),
                ("Métier", ligne[4]),
                ("Salaire", ligne[5]),
            ]
        classe = self.nom_classe(ligne[5]) if len(ligne) > 5 else ""
        matricule = ligne[4] if len(ligne) > 4 else ""
        return [
            ("ID", ligne[0]),
            ("Nom", ligne[1]),
            ("Prénom", ligne[2]),
            ("Âge", ligne[3]),
            ("Matricule", matricule),
            ("Classe", classe),
        ]

    def connexion(self):
        self.BtnRetour.clicked.connect(self.retour_demande.emit)
        self.champ_recherche.textChanged.connect(self.filtrer_apercu)
        self.apercu_des_users()
        self.listes_apercu.itemClicked.connect(self.get_user_click)
        self.radio_groupe.buttonClicked.connect(self.get_bt)

    def remplir_liste(self, users):
        self.listes_apercu.clear()
        for user in users:
            text = f"ID: {user[0]}: {user[1]}  {user[2]}"
            item = QtWidgets.QListWidgetItem(text)
            item.setData(QtCore.Qt.UserRole, user[0])
            self.listes_apercu.addItem(item)

    def apercu_des_users(self):
        self.remplir_liste(self.utilisateurs_actifs())

    def get_user_click(self, item):
        user_id = item.data(QtCore.Qt.UserRole)
        rows = self.fiche_par_id(user_id)
        if not rows or isinstance(rows, str):
            return

        self.deletelater(self.form)
        for libelle, valeur in self.ligne_vers_champs(rows[0]):
            self.form.addRow(f"<b>{libelle}</b>", QLabel(f"<b>{valeur}</b>"))

    def filtrer_apercu(self, texte: str):
        q = (texte or '').strip().lower()
        users = self.utilisateurs_actifs()
        if q:
            users = [
                i for i in users
                if q in str(i[1]).lower() or q in str(i[2]).lower() or q in str(i[0])
            ]
        self.remplir_liste(users)

    def deletelater(self, layout) -> None:
        if layout is None:
            return
        while layout.rowCount():
            layout.removeRow(0)




if __name__ == "__main__":

    app = QApplication(sys.argv)
    window = RecherchePage()
    with open('../assets/styles.qss', 'r') as f:
        styles = f.read()
        window.setStyleSheet(styles)

    window.show()
    sys.exit(app.exec())
