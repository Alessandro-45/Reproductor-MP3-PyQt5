import sys
from PyQt5.QtWidgets import QApplication
from PyQt5.QtCore import Qt, QCoreApplication
from ui.main_window import MainWindow

def main():
    # Habilitar soporte para pantallas de alta densidad de pixeles (High DPI)
    # Esto asegura que la interfaz se vea nítida en pantallas 2K/4K.
    QApplication.setAttribute(Qt.AA_EnableHighDpiScaling, True)
    QApplication.setAttribute(Qt.AA_UseHighDpiPixmaps, True)

    app = QApplication(sys.argv)
    
    # Identidad de la aplicación para QSettings
    QCoreApplication.setApplicationName("MelodyFlow")
    QCoreApplication.setOrganizationName("Antigravity")

    # Iniciar e iniciar ventana principal
    window = MainWindow()
    window.show()
    
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()
