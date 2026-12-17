import sys

from Personnel.personnel import Personnels
from Services.service import Service
from PySide6 import QtCore
from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import (QWidget, QPushButton,
                               QVBoxLayout, QHBoxLayout,
                               QLineEdit, QFileDialog, QLabel,
                               QTextEdit,  QApplication,
                               QSpinBox, QFormLayout, QMessageBox,
                               )

class PersonnelPage(QWidget):
    retour_demande = QtCore.Signal()

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Inscription du personnel")
        self.setMinimumSize(720, 640)
        self.stack = None
        self.btn_choisir =\
            self.ageEdit =\
            self.BtnAjouter =\
            self.user_description =\
            self.nomEdit =\
            self.metierEdit =\
            self.salary =\
            self.BtnAjouter = \
            self.BtnRetour = \
            self.prenomEdit=\
            None



        self.setupUi()
        self.connexion()


    def setupUi(self):
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(32, 28, 32, 28)
        main_layout.setSpacing(20)
        header = QHBoxLayout()
        self.BtnRetour = QPushButton("Retour")
        self.BtnRetour.setObjectName("secondary-button")
        self.BtnRetour.setMinimumWidth(100)
        header.addWidget(self.BtnRetour, alignment=QtCore.Qt.AlignLeft)
        title_block = QVBoxLayout()
        title = QLabel("Inscription du personnel")
        title.setObjectName("page-title")
        subtitle = QLabel("Renseignez les informations du membre du personnel.")
        subtitle.setObjectName("page-subtitle")
        title_block.addWidget(title)
        title_block.addWidget(subtitle)
        header.addLayout(title_block)
        header.addStretch()
        main_layout.addLayout(header)

        form_card = QWidget()
        form_card.setObjectName("form-card")
        form = QFormLayout()
        form.setContentsMargins(24, 24, 24, 24)
        form.setHorizontalSpacing(24)
        form.setVerticalSpacing(14)
        form.setFieldGrowthPolicy(QFormLayout.ExpandingFieldsGrow)

        self.nomEdit = QLineEdit()
        self.nomEdit.setPlaceholderText("Nom")
        self.prenomEdit = QLineEdit()
        self.prenomEdit.setPlaceholderText("Prénom")
        self.ageEdit = QSpinBox()
        self.ageEdit.setRange(0,50)
        self.ageEdit.setValue(0)
        self.metierEdit = QLineEdit()
        self.salary = QSpinBox()
        self.salary.setMaximum(1000000)
        self.BtnAjouter = QPushButton("Ajouter")
        for field in (self.nomEdit, self.prenomEdit, self.ageEdit, self.metierEdit, self.salary):
            field.setMinimumHeight(42)

        form.addRow("Nom", self.nomEdit)
        form.addRow("Prénom", self.prenomEdit)
        form.addRow("Âge", self.ageEdit)
        form.addRow("Métier", self.metierEdit)
        form.addRow("Salaire", self.salary)

        form_card.setLayout(form)
        main_layout.addWidget(form_card)

        # le layout pour les params optionnel
        self.user_description = QTextEdit()
        self.user_description.setPlaceholderText('Déscription')
        self.user_description.setFocus()
        optional_card = QWidget()
        optional_card.setObjectName("form-card")
        optional_layout = QVBoxLayout(optional_card)
        optional_layout.setContentsMargins(24, 20, 24, 20)
        optional_layout.setSpacing(14)
        optionnel = QLabel("Informations complémentaires (facultatif)")
        optionnel.setObjectName("section-title")
        optional_layout.addWidget(optionnel)

        self.user_description = QLabel("Aucune photo")
        self.user_description.setFixedSize(120, 120)
        self.user_description.setAlignment(Qt.AlignCenter)
        self.user_description.setObjectName("photo-preview")
        self.btn_choisir = QPushButton("Changer la photo")
        optional_fields = QHBoxLayout()
        optional_fields.setSpacing(24)
        photo_layout = QVBoxLayout()
        photo_layout.addWidget(self.user_description, alignment=Qt.AlignCenter)
        photo_layout.addWidget(self.btn_choisir)
        optional_fields.addLayout(photo_layout)
        optional_fields.addStretch(1)
        optional_layout.addLayout(optional_fields)
        main_layout.addWidget(optional_card)
        main_layout.addStretch(1)
        self.BtnAjouter.setObjectName("primary-button")
        self.BtnAjouter.setMinimumHeight(48)
        main_layout.addWidget(self.BtnAjouter, alignment=Qt.AlignRight)

    def connexion(self):
        self.BtnRetour.clicked.connect(self.retour_demande.emit)
        self.BtnAjouter.clicked.connect(self.ajouter)
        self.btn_choisir.clicked.connect(self.choisir_image)

    def ajouter(self):
        service = Service()
        nom = self.nomEdit.text()
        prenom = self.prenomEdit.text()
        age = self.ageEdit.value()
        metier = self.metierEdit.text()
        salaire = self.salary.value()
        eleve = Personnels(nom, prenom, age, metier, salaire)
        try:
            service.save_personel(eleve)
            QMessageBox.information(self, 'Ajouter', 'Ajouté')
        except Exception as e:
            QMessageBox.warning(self, "Erreur", str(e))

        self.nomEdit.clear()
        self.prenomEdit.clear()
        self.ageEdit.setValue(0)
        self.metierEdit.clear()
        self.salary.clear()
        self.user_description.clear()
        self.user_description.clear()
        return


    # le signale de retour
    def choisir_image(self):
        chemin_fichier, _ = QFileDialog.getOpenFileName(
            None,
            "Choisir une photo de profil",
            f"/home/devle/Images/Screenshot",
            "Images (*.png *.jpg *.jpeg *.bmp)"
        )

        if chemin_fichier:
            if chemin_fichier:
                pixmap = QPixmap(chemin_fichier).scaled(
                    120, 120, Qt.KeepAspectRatioByExpanding, Qt.SmoothTransformation
                )
                self.user_description.setPixmap(pixmap)






if __name__ == "__main__":

    app = QApplication(sys.argv)
    window = PersonnelPage()
    with open('../assets/styles.qss', 'r') as f:
        styles = f.read()
        app.setStyleSheet(styles)
    window.show()
    sys.exit(app.exec())
