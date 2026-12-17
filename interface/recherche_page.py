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
        subtitle = QtWidgets.QLabel("Retrouvez rapidement une fiche et consultez ses informations.")
        subtitle.setObjectName("page-subtitle")
        title_block.addWidget(title)
        title_block.addWidget(subtitle)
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

    def check_btn_clicked(self):
        if self.radio_eleve.isChecked():
            action = 'Eleve'
            return action
        elif self.radio_prof.isChecked():
            action = 'Prof'
            return action
        elif self.radio_perso.isChecked():
            action = 'Perso'
            return action

        return None



    def connexion(self):
        self.BtnRetour.clicked.connect(self.retour_demande.emit)
        self.champ_recherche.textChanged.connect(self.filtrer_apercu)
        self.apercu_des_users()
        self.listes_apercu.itemClicked.connect(self.get_user_click)



    # ajouter les elements de l'aperçue
    def apercu_des_users(self):
        items = Service().get_eleves()
        self.listes_apercu.clear()
        for i in items:
            text = f"ID: {i[0]}: {i[1]}  {i[2]}"
            item = QtWidgets.QListWidgetItem(text)
            item.setData(QtCore.Qt.UserRole, i[0])
            self.listes_apercu.addItem(item)


    def get_user_click(self, item):
        user_click = item.data(QtCore.Qt.UserRole)
        user_click = Service().get_eleve_by_id(int(user_click))

        if user_click:
            ID = user_click[0][0]
            nom = user_click[0][1]
            prenom = user_click[0][2]
            age = user_click[0][3]
            metier = user_click[0][4]

            self.deletelater(self.form)
            self.form.addRow("<b>ID</b>", QLabel(f"<b>{ID}</b>"))
            self.form.addRow("<b>Nom</b>", QLabel(f"<b>{nom}</b>"))
            self.form.addRow("<b>Prénom</b>", QLabel(f"<b>{prenom}</b>"))
            self.form.addRow("<b>Âge</b>", QLabel(f"<b>{age}</b>"))
            self.form.addRow("<b>Métier</b>", QLabel(f"<b>{metier}</b>"))





    # Le filtrage du texte tapé
    def filtrer_apercu(self, texte: str):
        q = (texte or '').strip().lower()
        users = Service()
        users = users.get_eleves()
        filtres = []
        if not q:
            filtres = users
        else:
            for i in users:
                if q in str(i[1]).lower() or q in str(i[2]).lower() or q in str(i[0]):
                    filtres.append(i)
        self.listes_apercu.clear()
        for user in filtres:
            text = f"ID: {user[0]}: {user[1]}  {user[2]}"
            item = QtWidgets.QListWidgetItem(text)
            item.setData(QtCore.Qt.UserRole, user[0])
            self.listes_apercu.addItem(item)



    def deletelater(self, layout) -> None:
        if layout is not None:
            for i in reversed(range(self.form.count())):
                item = self.form.itemAt(i)


                widget = item.widget()
                if widget is not None:
                    widget.deleteLater()

                elif item.layout() is not None:
                    self.deleteLater()




if __name__ == "__main__":

    app = QApplication(sys.argv)
    window = RecherchePage()
    with open('../assets/styles.qss', 'r') as f:
        styles = f.read()
        window.setStyleSheet(styles)

    window.show()
    sys.exit(app.exec())
