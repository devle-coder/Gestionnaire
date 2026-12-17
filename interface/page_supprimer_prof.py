import sys

from Services.service import Service
from PySide6 import QtCore, QtWidgets
from PySide6.QtWidgets import (QWidget, QPushButton,QLabel, QApplication,
                               QListWidget, QVBoxLayout, QHBoxLayout,
                               QLineEdit,QMessageBox, QFormLayout
                               )

class PageSupprimeProfs(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Supprimer un professeur")
        self.setMinimumSize(700, 540)

        self.setupUi()
        self.connexion()


    def setupUi(self):
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(28, 24, 28, 24)
        main_layout.setSpacing(18)
        header = QHBoxLayout()
        self.BtnRetour = QPushButton("Retour")
        self.BtnRetour.setObjectName("secondary-button")
        self.BtnRetour.setMinimumWidth(100)
        header.addWidget(self.BtnRetour)
        title = QLabel("Professeurs")
        title.setObjectName("page-title")
        header.addWidget(title)
        header.addStretch()
        main_layout.addLayout(header)

        self.champ_de_recherche = QLineEdit()
        self.champ_de_recherche.setPlaceholderText("Rechercher un professeur par nom ou identifiant…")
        self.champ_de_recherche.setMinimumHeight(44)
        self.btn_supprimer = QPushButton("Supprimer")
        self.btn_supprimer.setObjectName('btn-sup')
        search_card = QWidget()
        search_card.setObjectName("content-card")
        search_layout = QVBoxLayout(search_card)
        search_layout.setContentsMargins(18, 18, 18, 18)
        search_layout.addWidget(self.champ_de_recherche)
        self.listes = QListWidget()
        self.listes.setObjectName("user_list")
        search_layout.addWidget(self.listes)
        main_layout.addWidget(search_card, 1)
        self.btn_supprimer.setMinimumHeight(46)
        main_layout.addWidget(self.btn_supprimer, alignment=QtCore.Qt.AlignRight)

    def connexion(self):
        self.apercu_des_users()
        self.champ_de_recherche.textChanged.connect(self.filtrer_apercu)
        self.btn_supprimer.clicked.connect(self.supprimer)

    def supprimer(self):
        service = Service()
        try:
            user_id = self.listes.currentItem().data(QtCore.Qt.UserRole)
            print(service.get_prof_by_id(user_id))
            service.delete_prof_by_id(user_id)
            QMessageBox.information(self, 'Succès', 'Supprimé')
            self.apercu_des_users()
            return True
        except Exception as e:
            QMessageBox.warning(self, 'Échouè', 'Échec veuillez sélectionné une personne ')
            return False

    def apercu_des_users(self):
        items = Service().get_profs()
        self.listes.clear()
        for i in items:
            text = f"{i[0]} • {i[1]} • {i[2]}"
            item = QtWidgets.QListWidgetItem(text)
            item.setData(QtCore.Qt.UserRole, i[0])
            self.listes.addItem(item)

    def filtrer_apercu(self, texte: str):
        q = (texte or '').strip().lower()
        users = Service()
        users = users.get_profs()
        filtres = []
        if not q:
            filtres = users[:10]
        else:
            for i in users:
                if q in str(i[1]).lower() or q in str(i[2]).lower() or q in str(i[0]):
                    filtres.append(i)
        self.listes.clear()
        for user in filtres[:10]:
            self.listes.addItem(f"{user[0]} • {user[1]} {user[2]}")




if __name__ == "__main__":

    app = QApplication(sys.argv)
    window = PageSupprimeProfs()
    with open('../assets/styles.qss', 'r') as f:
        styles = f.read()
        app.setStyleSheet(styles)
    window.show()
    sys.exit(app.exec())

