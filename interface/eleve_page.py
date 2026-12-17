import sys


from PySide6 import QtCore
from Eleves.eleve import Eleve
from Services.service import Service
from PySide6.QtGui import QPixmap, Qt

from PySide6.QtWidgets import (QWidget, QPushButton,
                               QListWidget, QVBoxLayout, QHBoxLayout,
                               QMainWindow, QLineEdit, QTimeEdit,
                               QTextEdit, QLabel, QApplication,
                               QSpinBox, QComboBox, QFormLayout, QMessageBox, QFileDialog
                               )

class ElevePage(QWidget):
    retour_demande = QtCore.Signal()

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Inscription d'élève")
        self.setMinimumSize(720, 600)
        self.stack = None
        self.BtnAjouter = None
        self.classeEdit = None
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
        title = QLabel("Inscription d’élève")
        title.setObjectName("page-title")
        subtitle = QLabel("Renseignez les informations de l’élève à inscrire.")
        subtitle.setObjectName("page-subtitle")
        title_block.addWidget(title)
        title_block.addWidget(subtitle)
        header.addLayout(title_block)
        header.addStretch()
        main_layout.addLayout(header)

        form_card = QWidget()
        form_card.setObjectName("form-card")
        self.BtnAjouter = QPushButton("Ajouter")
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
        self.ageEdit.setRange(5,20)
        self.ageEdit.setValue(0)
        self.classeEdit = QComboBox()
        self.classeEdit.addItems(self.get_all_classes())
        self.classeEdit.setCurrentIndex(0)
        self.classeEdit.setMinimumHeight(42)
        for field in (self.nomEdit, self.prenomEdit, self.ageEdit, self.classeEdit):
            field.setMinimumHeight(42)

        form.addRow("Nom", self.nomEdit)
        form.addRow("Prénom", self.prenomEdit)
        form.addRow("Âge", self.ageEdit)
        form.addRow("Classe", self.classeEdit)

        form_card.setLayout(form)
        main_layout.addWidget(form_card)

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
        self.BtnAjouter.clicked.connect(self.ajouter)
        self.btn_choisir.clicked.connect(self.choisir_image)



    def ajouter(self):
        service = Service()
        nom = self.nomEdit.text()
        prenom = self.prenomEdit.text()
        age = self.ageEdit.value()

        classe = self.classeEdit.currentText()
        clase_id = self.get_classe_id(classe)
        eleve = Eleve(nom, prenom, age)
        try:
            service.save_student(eleve, clase_id)
            QMessageBox.information(self, 'Ajouter', 'Ajouter')
        except Exception as e:
            QMessageBox.warning(self, "Erreur", str(e))

        self.nomEdit.clear()
        self.prenomEdit.clear()
        self.ageEdit.clear()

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
    def get_all_classes():
        base = Service().get_classes()
        return [i[1] for i in base]

    @staticmethod
    def get_classe_id(nom):
        base = Service().get_classe_id_by_nom(nom)
        if base:
            return base[0]
        return False







# astuce
# label = QLabel("&Nom :") # Le '&' souligne le 'N' et crée le raccourci Alt+N
# champ = QLineEdit()
# label.setBuddy(champ) # Lie le label au champ

if __name__ == "__main__":

    app = QApplication(sys.argv)
    window = ElevePage()
    with open('../assets/styles.qss', 'r') as f:
        styles = f.read()
        app.setStyleSheet(styles)
    window.show()
    sys.exit(app.exec())
