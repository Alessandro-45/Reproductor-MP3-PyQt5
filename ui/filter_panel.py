from PyQt5.QtWidgets import QFrame, QVBoxLayout, QPushButton, QLabel, QComboBox, QSpacerItem, QSizePolicy
from PyQt5.QtCore import pyqtSignal

class FilterPanel(QFrame):
    """
    Panel lateral izquierdo que contiene los controles de carga de directorio
    y los desplegables de filtrado por metadatos.
    """
    # Señales para comunicar cambios a la ventana principal
    folder_requested = pyqtSignal()
    filters_changed = pyqtSignal(str, str, str, str)  # (artista, genero, año, duracion)
    clear_requested = pyqtSignal()

    def __init__(self):
        super().__init__()
        self.setObjectName("sidebarFrame")
        self.setFixedWidth(240)
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(16, 20, 16, 20)
        layout.setSpacing(12)

        # Título del panel
        title_label = QLabel("BIBLIOTECA")
        title_label.setObjectName("appTitle")
        layout.addWidget(title_label)

        # Subtítulo descriptivo
        subtitle = QLabel("Filtros y Directorio")
        subtitle.setStyleSheet("color: #94A3B8; font-size: 11px; margin-bottom: 10px;")
        layout.addWidget(subtitle)

        # Botón para seleccionar carpeta
        self.btn_select_folder = QPushButton("Seleccionar Carpeta 📂")
        self.btn_select_folder.setObjectName("accentButton")
        self.btn_select_folder.clicked.connect(self.folder_requested.emit)
        layout.addWidget(self.btn_select_folder)

        # Etiqueta de ruta de carpeta actual
        self.lbl_folder_path = QLabel("Sin carpeta seleccionada")
        self.lbl_folder_path.setStyleSheet("color: #94A3B8; font-size: 11px; word-wrap: true;")
        self.lbl_folder_path.setWordWrap(True)
        layout.addWidget(self.lbl_folder_path)

        # Línea divisoria decorativa
        divider = QFrame()
        divider.setFrameShape(QFrame.HLine)
        divider.setFrameShadow(QFrame.Sunken)
        divider.setStyleSheet("background-color: #334155; max-height: 1px; margin-top: 10px; margin-bottom: 10px;")
        layout.addWidget(divider)

        # Filtro de Artista
        layout.addWidget(QLabel("Artista"))
        self.combo_artist = QComboBox()
        self.combo_artist.addItem("Todos")
        self.combo_artist.currentTextChanged.connect(self._on_filter_changed)
        layout.addWidget(self.combo_artist)

        # Filtro de Género
        layout.addWidget(QLabel("Género"))
        self.combo_genre = QComboBox()
        self.combo_genre.addItem("Todos")
        self.combo_genre.currentTextChanged.connect(self._on_filter_changed)
        layout.addWidget(self.combo_genre)

        # Filtro de Año
        layout.addWidget(QLabel("Año"))
        self.combo_year = QComboBox()
        self.combo_year.addItem("Todos")
        self.combo_year.currentTextChanged.connect(self._on_filter_changed)
        layout.addWidget(self.combo_year)

        # Filtro de Duración
        layout.addWidget(QLabel("Duración"))
        self.combo_duration = QComboBox()
        self.combo_duration.addItems(["Todos", "Corto (< 3 min)", "Medio (3-5 min)", "Largo (> 5 min)"])
        self.combo_duration.currentTextChanged.connect(self._on_filter_changed)
        layout.addWidget(self.combo_duration)

        # Botón para limpiar filtros
        self.btn_clear_filters = QPushButton("Limpiar Filtros 🧹")
        self.btn_clear_filters.clicked.connect(self.clear_filters)
        layout.addWidget(self.btn_clear_filters)

        # Espaciador vertical
        layout.addItem(QSpacerItem(20, 40, QSizePolicy.Minimum, QSizePolicy.Expanding))

        # Panel de estadísticas
        self.lbl_stats = QLabel("Canciones: 0 / 0")
        self.lbl_stats.setStyleSheet("color: #10B981; font-weight: bold; font-size: 12px; border-top: 1px solid #334155; padding-top: 10px;")
        layout.addWidget(self.lbl_stats)

    def set_current_folder(self, folder_path: str):
        """Muestra el nombre del directorio seleccionado (acortándolo si es muy largo)."""
        if len(folder_path) > 35:
            display_path = "..." + folder_path[-32:]
        else:
            display_path = folder_path
        self.lbl_folder_path.setText(display_path)
        self.lbl_folder_path.setToolTip(folder_path)

    def update_filters(self, artists: list, genres: list, years: list):
        """Actualiza las opciones de los combos bloqueando señales temporalmente."""
        # Bloquear señales para evitar múltiples filtros simultáneos al llenar combos
        self.combo_artist.blockSignals(True)
        self.combo_genre.blockSignals(True)
        self.combo_year.blockSignals(True)

        # Guardar valores seleccionados actualmente
        curr_artist = self.combo_artist.currentText()
        curr_genre = self.combo_genre.currentText()
        curr_year = self.combo_year.currentText()

        # Limpiar y rellenar Artistas
        self.combo_artist.clear()
        self.combo_artist.addItem("Todos")
        self.combo_artist.addItems(artists)

        # Limpiar y rellenar Géneros
        self.combo_genre.clear()
        self.combo_genre.addItem("Todos")
        self.combo_genre.addItems(genres)

        # Limpiar y rellenar Años
        self.combo_year.clear()
        self.combo_year.addItem("Todos")
        self.combo_year.addItems([str(y) for y in years])

        # Intentar restaurar selecciones previas si aún existen
        idx = self.combo_artist.findText(curr_artist)
        self.combo_artist.setCurrentIndex(idx if idx >= 0 else 0)

        idx = self.combo_genre.findText(curr_genre)
        self.combo_genre.setCurrentIndex(idx if idx >= 0 else 0)

        idx = self.combo_year.findText(curr_year)
        self.combo_year.setCurrentIndex(idx if idx >= 0 else 0)

        # Desbloquear señales
        self.combo_artist.blockSignals(False)
        self.combo_genre.blockSignals(False)
        self.combo_year.blockSignals(False)

    def clear_filters(self):
        """Restablece todos los desplegables al valor por defecto ('Todos')."""
        self.combo_artist.blockSignals(True)
        self.combo_genre.blockSignals(True)
        self.combo_year.blockSignals(True)
        self.combo_duration.blockSignals(True)

        self.combo_artist.setCurrentIndex(0)
        self.combo_genre.setCurrentIndex(0)
        self.combo_year.setCurrentIndex(0)
        self.combo_duration.setCurrentIndex(0)

        self.combo_artist.blockSignals(False)
        self.combo_genre.blockSignals(False)
        self.combo_year.blockSignals(False)
        self.combo_duration.blockSignals(False)

        # Emitir cambio de filtro y señal de limpieza
        self.clear_requested.emit()
        self._on_filter_changed()

    def update_stats(self, filtered_count: int, total_count: int):
        """Actualiza el contador inferior de canciones."""
        self.lbl_stats.setText(f"Mostrando: {filtered_count} / {total_count}")

    def _on_filter_changed(self):
        """Handler interno que lee los valores y emite la señal filters_changed."""
        artist = self.combo_artist.currentText()
        genre = self.combo_genre.currentText()
        year = self.combo_year.currentText()
        duration = self.combo_duration.currentText()
        self.filters_changed.emit(artist, genre, year, duration)
