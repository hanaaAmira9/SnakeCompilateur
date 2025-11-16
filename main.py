
import sys
from pathlib import Path

from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QTextEdit, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QFileDialog, QMessageBox, QSplitter, QLabel, QMenuBar, QMenu,
    QDialog, QScrollArea
)
from PyQt6.QtGui import QIcon, QPixmap, QActionEvent, QKeySequence , QAction
from PyQt6.QtCore import Qt, QSize
import snakelexer
import snakeParser
from recent_files import load_recent_files, add_to_recent
from functools import partial

class WelcomePage(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("SnakeCode Compiler – Welcome")
        self.resize(980, 600)

        # ----------- STYLE GLOBAL LIGHT MODE -----------
        self.setStyleSheet("""
            QWidget { 
                background-color: #f5f5f5;
                color: #333333;
                font-family: Segoe UI, Arial;
            }
            QPushButton {
                background-color: #ffffff;
                border: 1px solid #cccccc;
                padding: 16px;
                border-radius: 10px;
                font-size: 17px;
                color: #222222;
            }
            QPushButton:hover {
                background-color: #eaeaea;
                border: 1px solid #bcbcbc;
            }
            QLabel {
                color: #333333;
            }
        """)

        main_layout = QHBoxLayout(self)
        main_layout.setContentsMargins(40, 40, 40, 40)
        main_layout.setSpacing(40)

        # ==========================================
        #   PANEL GAUCHE (LOGO + INFO)
        # ==========================================
        left_panel = QWidget()
        left_layout = QVBoxLayout(left_panel)
        left_layout.setSpacing(20)

        # LOGO
        logo = QLabel()
        pix = QPixmap("snake.png")

        if not pix.isNull():
            pix = pix.scaled(
                160,
                160,
                Qt.AspectRatioMode.KeepAspectRatio,
                Qt.TransformationMode.SmoothTransformation
            )
            logo.setPixmap(pix)

        logo.setAlignment(Qt.AlignmentFlag.AlignCenter)

        app_name = QLabel("SnakeCode Compiler")
        app_name.setStyleSheet("font-size: 28px; font-weight: bold;")
        app_name.setAlignment(Qt.AlignmentFlag.AlignCenter)

        version = QLabel("Version 1.0.0 — Novembre 2024")
        version.setStyleSheet("font-size: 14px; color: #777777;font-weight: bold;")
        version.setAlignment(Qt.AlignmentFlag.AlignCenter)

        author = QLabel("Developer par: ")
        author1 = QLabel(". Taha Hanaa Amira . Taha Wahiba . Benamara Feriel Marina ")
        author.setStyleSheet("font-size: 16px; color: black;font-weight: bold;")
        author1.setStyleSheet("font-size: 14px; color: #777777;font-weight: bold;")
        author.setAlignment(Qt.AlignmentFlag.AlignCenter)
        left_layout.addStretch()
        left_layout.addWidget(logo)
        left_layout.addWidget(app_name)
        left_layout.addWidget(version)
        left_layout.addWidget(author)
        left_layout.addWidget(author1)

        left_layout.addStretch()

        # ==========================================
        #   PANEL DROIT (BOUTONS)
        # ==========================================
        right_panel = QWidget()
        right_layout = QVBoxLayout(right_panel)
        right_layout.setSpacing(25)
        right_layout.setAlignment(Qt.AlignmentFlag.AlignTop)

        title = QLabel("Welcome")
        title.setStyleSheet("font-size: 32px; font-weight: bold; color: #222222;")

        subtitle = QLabel("Choisissez une action pour commencer")
        subtitle.setStyleSheet("font-size: 16px; color: #555555;")

        # ----- BOUTONS -----
        btn_layout = QHBoxLayout()
        btn_layout.setSpacing(20)  # espace entre les boutons

        btn_new = QPushButton("\nCree un fichier\n")
        btn_new.clicked.connect(self.new_file)

        btn_open = QPushButton("\nOuvrir un fichier\n")
        btn_open.clicked.connect(self.open_file_dialog)

        # Ajouter les boutons au layout horizontal
        btn_layout.addWidget(btn_new)
        btn_layout.addWidget(btn_open)

        # Ajouter ce layout au layout vertical droit


        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet("""
            QScrollArea {
                border: none;
                background-color: #f9f9f9;
            }
            QScrollBar:vertical {
                border: none;
                background: #f0f0f0;
                width: 12px;
                margin: 0px 0px 0px 0px;
                border-radius: 6px;
            }
            QScrollBar::handle:vertical {
                background: #c0c0c0;
                min-height: 20px;
                border-radius: 6px;
            }
            QScrollBar::handle:vertical:hover {
                background: #a0a0a0;
            }
            QScrollBar::add-line, QScrollBar::sub-line {
                height: 0;
            }
        """)

        content = QWidget()
        vbox = QVBoxLayout(content)

        # Titre de la section Recent Files
        recent_title = QLabel("🕒 Fichiers récents")
        recent_title.setStyleSheet("font-size: 20px; font-weight: bold; color: #222222; margin-bottom: 10px;")
        recent_title.setAlignment(Qt.AlignmentFlag.AlignLeft)
        vbox.addWidget(recent_title)

        # Charger les fichiers récents
        recent = load_recent_files()  # fonction que tu as pour lire le JSON
        if not recent:
            empty_lbl = QLabel("Aucun fichier récent")
            empty_lbl.setStyleSheet("font-size: 14px; color: #888888; margin-left: 12px;")
            vbox.addWidget(empty_lbl)
        else:
            for path in recent:
                lbl = QLabel(path)
                lbl.setStyleSheet("font-size: 14px; color: #444444; margin-left: 12px;")
                lbl.setToolTip(path)
                vbox.addWidget(lbl)

        content.setLayout(vbox)
        scroll.setWidget(content)

        # Ajouter au layout droit
        right_layout.addWidget(title)
        right_layout.addWidget(subtitle)
        right_layout.addSpacing(20)
        right_layout.addLayout(btn_layout)
        right_layout.addWidget(scroll)
        right_layout.addStretch()

        main_layout.addWidget(left_panel, 1)
        main_layout.addWidget(right_panel, 2)

    # ==========================================
    #   ACTIONS
    # ==========================================
    def new_file(self):
        self.editor = MainWindow()
        self.editor.show()
        self.editor.new_document()
        self.close()

    def open_file_dialog(self):
        self.editor = MainWindow()
        self.editor.show()
        self.editor.open_file()
        self.close()

    def open_recent(self):
        recent = load_recent_files()  # fonction que tu dois avoir qui lit le JSON
        if not recent:
            QMessageBox.information(self, "Recent Files", "Aucun fichier récent.")
            return

        dlg = QDialog(self)
        dlg.setWindowTitle("Fichiers récents")
        dlg.resize(600, 400)
        layout = QVBoxLayout(dlg)


        dlg.exec()


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        # État principal
        self.current_file = ""          # chemin du fichier ouvert
        self.current_content = ""       # contenu tel que chargé/sauvegardé
        self.data = ""                  # contenu courant (utilisé par les analyseurs)
        self.is_fullscreen = False

        self.setWindowTitle("SnakeCode")
        # icône si disponible
        icon_path = Path("snake.png")
        if icon_path.exists():
            self.setWindowIcon(QIcon(str(icon_path)))

        self.resize(1000, 700)
        self._create_actions()
        self._create_menus()
        self._create_main_layout()
        self._connect_shortcuts()

    # ---------- Création actions et menus ----------
    def _create_actions(self):
        # Actions de fichiers
        self.new_action = QAction("Nouveau", self)
        self.new_action.setShortcut(QKeySequence("Ctrl+N"))
        self.new_action.triggered.connect(self.new_document)

        self.open_action = QAction("Ouvrir", self)
        self.open_action.setShortcut(QKeySequence("Ctrl+O"))
        self.open_action.triggered.connect(self.open_file)

        self.save_action = QAction("Enregistrer", self)
        self.save_action.setShortcut(QKeySequence("Ctrl+S"))
        self.save_action.triggered.connect(self.save_file)
        self.save_action.setEnabled(False)

        self.save_as_action = QAction("Enregistrer sous", self)
        # pas de raccourci identique au save
        self.save_as_action.triggered.connect(self.save_as)
        self.save_as_action.setEnabled(False)

        self.clear_action = QAction("Effacer tout", self)
        self.clear_action.setShortcut(QKeySequence("Ctrl+W"))
        self.clear_action.triggered.connect(self.clear_editor)
        self.clear_action.setEnabled(False)

        self.exit_action = QAction("Quitter", self)
        self.exit_action.triggered.connect(self.close)

        # Vue
        self.fullscreen_action = QAction("Plein écran", self)
        self.fullscreen_action.setShortcut(QKeySequence("F11"))
        self.fullscreen_action.triggered.connect(self.toggle_fullscreen)

        self.exit_fullscreen_action = QAction("Quitter le plein écran", self)
        self.exit_fullscreen_action.setShortcut(QKeySequence("Escape"))
        self.exit_fullscreen_action.triggered.connect(self.exit_fullscreen)

        # Run
        self.lex_action = QAction("Analyse Lexical", self)
        self.lex_action.triggered.connect(self.run_lexical_analysis)

        self.syntax_action = QAction("Analyse Syntaxique", self)
        self.syntax_action.triggered.connect(self.run_syntax_analysis)

        self.semantic_action = QAction("Analyse Semantique", self)
        self.semantic_action.triggered.connect(self.run_semantic_analysis)

        # Help
        self.doc_action = QAction("Aide sur SnakeCode", self)
        self.doc_action.triggered.connect(self.open_documentation)

        self.props_action = QAction("A propos de SnakeCode", self)
        self.props_action.triggered.connect(self.open_props)

    def _create_menus(self):
        menubar = self.menuBar()

        file_menu = menubar.addMenu("Fichier")
        file_menu.addAction(self.new_action)
        file_menu.addSeparator()
        file_menu.addAction(self.open_action)
        file_menu.addSeparator()
        file_menu.addAction(self.save_action)
        file_menu.addSeparator()
        file_menu.addAction(self.save_as_action)
        file_menu.addSeparator()
        file_menu.addAction(self.clear_action)
        file_menu.addSeparator()
        file_menu.addAction(self.exit_action)

        run_menu = menubar.addMenu("Run")
        run_menu.addAction(self.lex_action)
        run_menu.addSeparator()
        run_menu.addAction(self.syntax_action)
        run_menu.addSeparator()
        run_menu.addAction(self.semantic_action)

        view_menu = menubar.addMenu("Vue")
        view_menu.addAction(self.fullscreen_action)
        view_menu.addSeparator()
        view_menu.addAction(self.exit_fullscreen_action)

        help_menu = menubar.addMenu("Aide")
        help_menu.addAction(self.doc_action)
        help_menu.addSeparator()
        help_menu.addAction(self.props_action)

    # ---------- Interface principale ----------
    def _create_main_layout(self):
        central = QWidget()
        self.setCentralWidget(central)

        main_layout = QHBoxLayout()
        central.setLayout(main_layout)

        splitter = QSplitter(Qt.Orientation.Horizontal)
        main_layout.addWidget(splitter)

        # -- Éditeur (gauche) --
        left_widget = QWidget()
        left_layout = QVBoxLayout()
        left_widget.setLayout(left_layout)

        # Bandeau accueil / logo
        header = QWidget()
        header_layout = QHBoxLayout()
        header.setLayout(header_layout)
        header_label = QLabel("BIENVENUE - SnakeCode  v1.1")
        header_layout.addWidget(header_label)
        left_layout.addWidget(header)

        # QTextEdit principal (equivalent text_area)
        self.text_area = QTextEdit()
        left_layout.addWidget(self.text_area)

        # -- Zone droite : boutons et résultats (display) --
        right_widget = QWidget()
        right_layout = QVBoxLayout()
        right_widget.setLayout(right_layout)
        right_widget.setMinimumWidth(280)

        # Boutons avec images (si images manquantes on utilise texte)
        btn_layout = QHBoxLayout()
        self.btn_lex = QPushButton()
        self.btn_lex.setToolTip("Analyse lexicale")
        pix = self._load_icon_pixmap("alphabet.png")
        if pix:
            self.btn_lex.setIcon(QIcon(pix))
            self.btn_lex.setIconSize(QSize(24, 24))
        else:
            self.btn_lex.setText("Lexical")
        self.btn_lex.clicked.connect(self.run_lexical_analysis)
        btn_layout.addWidget(self.btn_lex)

        self.btn_syntax = QPushButton()
        self.btn_syntax.setToolTip("Analyse syntaxique")
        pix2 = self._load_icon_pixmap("syntax.png")
        if pix2:
            self.btn_syntax.setIcon(QIcon(pix2))
            self.btn_syntax.setIconSize(QSize(24, 24))
        else:
            self.btn_syntax.setText("Syntaxe")
        self.btn_syntax.clicked.connect(self.run_syntax_analysis)
        btn_layout.addWidget(self.btn_syntax)

        self.btn_sem = QPushButton()
        self.btn_sem.setToolTip("Analyse sémantique")
        pix3 = self._load_icon_pixmap("thinking.png")
        if pix3:
            self.btn_sem.setIcon(QIcon(pix3))
            self.btn_sem.setIconSize(QSize(24, 24))
        else:
            self.btn_sem.setText("Sémantique")
        self.btn_sem.clicked.connect(self.run_semantic_analysis)
        btn_layout.addWidget(self.btn_sem)

        right_layout.addLayout(btn_layout)

        # Zone de texte read-only pour les résultats (équivalent text_display)
        self.text_display = QTextEdit()
        self.text_display.setReadOnly(True)
        right_layout.addWidget(self.text_display)

        # Ajouter widgets au splitter
        splitter.addWidget(left_widget)
        splitter.addWidget(right_widget)
        splitter.setSizes([700, 300])

        # Connecter détection de modification pour activer Enregistrer
        self.text_area.textChanged.connect(self._on_text_changed)

    def _load_icon_pixmap(self, filename):
        p = Path(filename)
        if p.exists():
            return QPixmap(str(p))
        return None

    # ---------- Événements et fonctions de fichier ----------
    def _on_text_changed(self):
        # Si le contenu en mémoire diffère, activer options de sauvegarde
        current_text = self.text_area.toPlainText()
        if current_text != self.current_content:
            self.save_action.setEnabled(True)
            self.save_as_action.setEnabled(True)
            self.clear_action.setEnabled(True)
            # data reflète le contenu courant (équivalent variable data)
            self.data = current_text
        else:
            # pas de modifications
            self.save_action.setEnabled(False)

    def new_document(self):
        # Si modifications non sauvegardées -> demander
        if self._maybe_save_changes() is False:
            return
        # réinitialiser
        self.text_area.clear()
        self.text_display.clear()
        self.current_file = ""
        self.current_content = ""
        self.data = ""
        self.save_action.setEnabled(False)
        self.save_as_action.setEnabled(False)
        self.clear_action.setEnabled(False)

    def open_file(self):
        # Si modifications non sauvegardées -> demander
        if self._maybe_save_changes() is False:
            return

        filters = "Snakes Files (*.snk);;All Files (*.*)"
        path, _ = QFileDialog.getOpenFileName(self, "Ouvrir un fichier", "", filters)
        if path:
            try:
                with open(path, "r", encoding="utf-8") as f:
                    content = f.read()
            except Exception as e:
                QMessageBox.critical(self, "Erreur", f"Impossible d'ouvrir le fichier:\n{e}")
                return

            self.text_area.setPlainText(content)
            self.current_file = path
            self.current_content = content
            self.data = content
            self.text_display.clear()
            self.save_action.setEnabled(False)
            self.save_as_action.setEnabled(True)
            self.clear_action.setEnabled(True)
            add_to_recent(path)

    def save_as(self):
        filters = "Snakes Files (*.snk);;All Files (*.*)"
        path, _ = QFileDialog.getSaveFileName(self, "Enregistrer sous", self.current_file or "", filters)
        if path:
            try:
                content = self.text_area.toPlainText()
                with open(path, "w", encoding="utf-8") as f:
                    f.write(content)
                self.current_file = path
                self.current_content = content
                self.data = content
                self.save_action.setEnabled(False)
                add_to_recent(path)
            except Exception as e:
                QMessageBox.critical(self, "Erreur", f"Impossible d'enregistrer le fichier:\n{e}")

    def save_file(self):
        if self.current_file:
            try:
                content = self.text_area.toPlainText()
                with open(self.current_file, "w", encoding="utf-8") as f:
                    f.write(content)
                self.current_content = content
                self.data = content
                self.save_action.setEnabled(False)
                add_to_recent(self.current_file)
                QMessageBox.information(self, "Enregistré", "Fichier sauvegardé avec succès.")
            except Exception as e:
                QMessageBox.critical(self, "Erreur", f"Impossible d'enregistrer le fichier:\n{e}")
        else:
            # sinon appeler save_as
            self.save_as()

    def clear_editor(self):
        self.text_area.clear()
        # Mise à jour de l'état
        self.data = ""
        self.current_content = ""
        self.current_file = ""
        self.save_action.setEnabled(False)
        self.save_as_action.setEnabled(False)
        self.clear_action.setEnabled(False)

    def _maybe_save_changes(self):
        """
        Retourne False si l'utilisateur annule l'opération.
        """
        if self.text_area.toPlainText().strip() != self.current_content.strip():
            # demande
            resp = QMessageBox.question(
                self, "Sauvegarder les modifications",
                "Voulez-vous sauvegarder les modifications ?",
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No | QMessageBox.StandardButton.Cancel
            )
            if resp == QMessageBox.StandardButton.Cancel:
                return False
            if resp == QMessageBox.StandardButton.Yes:
                self.save_file()
        return True

    # ---------- Analyseurs (gardés tels quels) ----------
    def run_lexical_analysis(self):
        if not self.data:
            self._show_error_display("Erreur : Aucun fichier chargé.")
            return
        self._show_info_display("Résultats de l'analyse lexicale:\n")
        try:
            result = snakelexer.lexical_Analysis(self.data, "")
        except Exception as e:
            result = f"Erreur pendant l'analyse lexicale:\n{e}"
        self._append_to_display(result)

    def run_syntax_analysis(self):
        if not self.data:
            self._show_error_display("Erreur : Aucun fichier chargé.")
            return
        self._show_info_display("Résultats de l'analyse syntaxique:\n")
        try:
            result = snakeParser.syntax_analysis(self.data, "")
        except Exception as e:
            result = f"Erreur pendant l'analyse syntaxique:\n{e}"
        self._append_to_display(result)

    def run_semantic_analysis(self):
        if not self.data:
            self._show_error_display("Erreur : Aucun fichier chargé.")
            return
        self._show_info_display("Résultats de l'analyse sémantique:\n")
        try:
            result = snakeParser.semantic_analysis(self.data, "")
        except Exception as e:
            result = f"Erreur pendant l'analyse sémantique:\n{e}"
        self._append_to_display(result)

    # ---------- Helpers affichage ----------
    def _show_error_display(self, msg):
        self.text_display.setPlainText(msg)

    def _show_info_display(self, header=None):
        if header is None:
            header = ""
        self.text_display.setPlainText(header)

    def _append_to_display(self, text):
        prev = self.text_display.toPlainText()
        if prev and not prev.endswith("\n"):
            prev += "\n"
        self.text_display.setPlainText(prev + str(text))

    # ---------- Fullscreen ----------
    def toggle_fullscreen(self):
        self.is_fullscreen = not self.is_fullscreen
        self.setWindowState(self.windowState() ^ Qt.WindowState.WindowFullScreen)

    def exit_fullscreen(self):
        self.is_fullscreen = False
        self.setWindowState(self.windowState() & ~Qt.WindowState.WindowFullScreen)

    # ---------- Dialogues d'aide / props ----------
    def open_documentation(self):
        dlg = QDialog(self)
        dlg.setWindowTitle("Documentation sur le langage Snake")
        dlg.setModal(False)
        dlg.resize(600, 400)

        layout = QVBoxLayout()
        dlg.setLayout(layout)

        # Image si disponible
        pix = self._load_icon_pixmap("snake.png")
        if pix:
            lbl = QLabel()
            lbl.setPixmap(pix.scaledToWidth(160, Qt.TransformationMode.SmoothTransformation))
            lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
            layout.addWidget(lbl)

        text = (
            "Le compilateur Snake permet aux utilisateurs de créer des versions personnalisées du jeu Snake à partir d'un code source "
            "écrit dans un langage simplifié. Le processus de compilation se fait en plusieurs étapes :\n\n"
            "- Écriture du code source\n- Analyse lexicale\n- Analyse syntaxique\n- Analyse sémantique\n"
        )
        txt = QTextEdit()
        txt.setReadOnly(True)
        txt.setPlainText(text)
        layout.addWidget(txt)

        dlg.exec()

    def open_props(self):
        dlg = QDialog(self)
        dlg.setWindowTitle("A propos de SnakeCode")
        dlg.resize(480, 520)
        layout = QVBoxLayout()
        dlg.setLayout(layout)

        txt = QTextEdit()
        txt.setReadOnly(True)
        props_text = (
            "MIT License\nVersion 1.1 , November 2024\nCopyright (c) 2024 ING 3 Security\n\n"
            "Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files "
            "(the \"Software\"), to deal in the Software without restriction...\n\n"
            "Informations :\n"
            "***Le compilateur Snake : est un programme conçu pour prendre le code source du Snake\n"
            "***Développeurs : Taha Hanaa, Taha Wahiba, Benamara Marina\n"
            "📧 Contact : support@snkcode.com\n"
        )
        txt.setPlainText(props_text)
        layout.addWidget(txt)

        dlg.exec()

    # ---------- Raccourcis clavier supplémentaires ----------
    def _connect_shortcuts(self):
        # Les raccourcis sont déjà associés aux QAction via setShortcut,
        # on s'assure que les raccourcis globaux fonctionnent
        # (les QActions sont déjà ajoutées aux menus, donc elles fonctionnent)
        pass

    # Fermer proprement (demander sauvegarde si nécessaire)
    def closeEvent(self, event):
        if self._maybe_save_changes() is False:
            event.ignore()
        else:
            event.accept()


# ----- Exécution de l'application -----
def main():
    app = QApplication(sys.argv)
    win = WelcomePage()
    win.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
