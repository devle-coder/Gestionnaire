import sys
from Prof.professeurs import Professeurs
from Services.service import Service

from PySide6 import QtWidgets, QtCore
from PySide6.QtGui import Qt, QPixmap
from PySide6.QtWidgets import (
                        QWidget, QLabel, QTextEdit,
                        QPushButton, QMessageBox, QFormLayout,
                        QSpinBox, QDateEdit, QApplication, QHBoxLayout,
                        QVBoxLayout, QLineEdit, QComboBox, QFileDialog
)

class ProfPage(QWidget):
    retour_demande = QtCore.Signal()

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Inscription d'un professeur")
        self.setMinimumSize(720, 600)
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
        title = QLabel("Inscription d’un professeur")
        title.setObjectName("page-title")
        subtitle = QLabel("Renseignez les informations du professeur.")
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
        form.setVerticalSpacing(16)
        form.setFieldGrowthPolicy(QFormLayout.ExpandingFieldsGrow)

        self.nomEdit = QLineEdit()
        self.nomEdit.setPlaceholderText("Nom")
        self.prenomEdit = QLineEdit()
        self.prenomEdit.setPlaceholderText("Prénom")
        self.ageEdit = QSpinBox()
        self.ageEdit.setRange(0, 60)
        self.ageEdit.setValue(0)


        self.BtnAjouter = QPushButton("Ajouter")
        for field in (self.nomEdit, self.prenomEdit, self.ageEdit):
            field.setMinimumHeight(42)
        form.addRow("Nom", self.nomEdit)
        form.addRow("Prénom", self.prenomEdit)
        form.addRow("Âge", self.ageEdit)
        form_card.setLayout(form)
        main_layout.addWidget(form_card)

        # le layout pour les params optionnel
        optional_card = QWidget()
        optional_card.setObjectName("form-card")
        optional_layout = QVBoxLayout(optional_card)
        optional_layout.setContentsMargins(24, 20, 24, 20)
        optional_layout.setSpacing(14)
        user_description = QTextEdit()
        user_description.setPlaceholderText("Description (facultatif)")
        user_description.setMinimumHeight(105)
        optionnel = QLabel("Informations complémentaires (facultatif)")
        optionnel.setObjectName("section-title")
        optional_layout.addWidget(optionnel)
        optional_fields = QHBoxLayout()
        optional_fields.setSpacing(24)
        self.label_photo = QLabel("Aucune photo")
        self.label_photo.setFixedSize(120, 120)
        self.label_photo.setAlignment(Qt.AlignCenter)
        self.label_photo.setObjectName("photo-preview")
        self.btn_choisir = QPushButton("Changer la photo")
        photo_layout = QVBoxLayout()
        photo_layout.addWidget(self.label_photo, alignment=Qt.AlignCenter)
        photo_layout.addWidget(self.btn_choisir)
        optional_fields.addLayout(photo_layout)
        optional_fields.addWidget(user_description, 1)
        optional_layout.addLayout(optional_fields)
        main_layout.addWidget(optional_card)
        main_layout.addStretch(1)
        self.BtnAjouter.setObjectName("primary-button")
        self.BtnAjouter.setMinimumHeight(48)
        main_layout.addWidget(self.BtnAjouter, alignment=Qt.AlignRight)

    def connexion(self):
        self.BtnRetour.clicked.connect(self.retour_demande.emit)
        self.BtnAjouter.clicked.connect(self.enregistre)
        self.btn_choisir.clicked.connect(self.choisir_image)

    def enregistre(self):
        service = Service()
        nom = self.nomEdit.text()
        prenom = self.prenomEdit.text()
        age = self.ageEdit.value()

        prof = Professeurs(nom, prenom, age)
        try:
            service.save_tech(prof)
            QMessageBox.information(self, 'Ajouter', 'Ajouter')
        except Exception as e:
            QMessageBox.warning(self, "Erreur", str(e))

        self.nomEdit.clear()
        self.prenomEdit.clear()
        self.ageEdit.setValue(0)
        self.label_photo.setText("Aucune photo")
        return

    def choisir_image(self):
        chemin_fichier, _ = QFileDialog.getOpenFileName(
            None,  # Widget parent (ou self dans une classe)
            "Choisir une photo de profil",  # Titre de la fenêtre
            "",  # Dossier de départ ("" = dernier dossier ouvert)
            "Images (*.png *.jpg *.jpeg *.bmp)"  # Filtre de fichiers
        )

        if chemin_fichier:
            if chemin_fichier:
                pixmap = QPixmap(chemin_fichier).scaled(
                    120, 120, Qt.KeepAspectRatioByExpanding, Qt.SmoothTransformation
                )
                self.label_photo.setPixmap(pixmap)

    @staticmethod
    def get_matieres():
        mat = Service().get_matieres()
        filte = [i[1] for i in mat]
        return filte



if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    window = ProfPage()
    with open('../assets/styles.qss', 'r') as f:
        app.setStyleSheet(f.read())
    window.show()
    app.exec()