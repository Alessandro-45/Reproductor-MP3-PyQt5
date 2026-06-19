from PyQt5.QtWidgets import QTableWidget, QTableWidgetItem, QHeaderView, QAbstractItemView
from PyQt5.QtCore import pyqtSignal, Qt

def format_duration(seconds: float) -> str:
    """Convierte segundos a formato MM:SS."""
    if not seconds or seconds < 0:
        return "00:00"
    mins = int(seconds) // 60
    secs = int(seconds) % 60
    return f"{mins:02d}:{secs:02d}"


class PlaylistTable(QTableWidget):
    """
    Tabla interactiva que muestra el listado de canciones y sus metadatos.
    """
    # Señal cuando se hace doble clic para reproducir una canción
    song_selected = pyqtSignal(int)  # Emite el índice de la canción seleccionada

    def __init__(self):
        super().__init__()
        self.songs = []  # Copia de la lista actual cargada
        self.playing_path = "" # Ruta del tema actualmente reproduciéndose
        self.init_ui()

    def init_ui(self):
        # Configurar columnas
        self.setColumnCount(6)
        self.setHorizontalHeaderLabels([
            "Título", "Artista", "Álbum", "Género", "Año", "Duración"
        ])
        
        # Ajustes de interacción
        self.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.setSelectionMode(QAbstractItemView.SingleSelection)
        self.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.setAlternatingRowColors(True)
        self.setShowGrid(False)
        self.verticalHeader().setVisible(False)
        
        # Ancho y comportamiento de las columnas
        header = self.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.Stretch)       # Título se estira
        header.setSectionResizeMode(1, QHeaderView.ResizeToContents) # Artista
        header.setSectionResizeMode(2, QHeaderView.ResizeToContents) # Álbum
        header.setSectionResizeMode(3, QHeaderView.ResizeToContents) # Género
        header.setSectionResizeMode(4, QHeaderView.ResizeToContents) # Año
        header.setSectionResizeMode(5, QHeaderView.Fixed)            # Duración
        self.setColumnWidth(5, 75)

        # Conectar el doble clic de fila
        self.doubleClicked.connect(self._on_row_double_clicked)

    def populate_songs(self, songs_list: list):
        """Llena la tabla con la lista de canciones proporcionada."""
        self.songs = songs_list
        self.setRowCount(0)
        self.setRowCount(len(songs_list))

        for row, song in enumerate(songs_list):
            # Formatear título. Si es la que suena, le ponemos un indicador visual.
            title_text = song["title"]
            if song["path"] == self.playing_path:
                title_text = "▶  " + title_text

            # Crear celdas
            item_title = QTableWidgetItem(title_text)
            item_artist = QTableWidgetItem(song["artist"])
            item_album = QTableWidgetItem(song["album"])
            item_genre = QTableWidgetItem(song["genre"])
            item_year = QTableWidgetItem(str(song["year"]))
            item_duration = QTableWidgetItem(format_duration(song["duration"]))

            # Alinear duración y año al centro
            item_year.setTextAlignment(Qt.AlignCenter)
            item_duration.setTextAlignment(Qt.AlignCenter)

            # Insertar en la tabla
            self.setItem(row, 0, item_title)
            self.setItem(row, 1, item_artist)
            self.setItem(row, 2, item_album)
            self.setItem(row, 3, item_genre)
            self.setItem(row, 4, item_year)
            self.setItem(row, 5, item_duration)

            # Estilo si es el tema reproduciéndose
            if song["path"] == self.playing_path:
                for col in range(6):
                    cell = self.item(row, col)
                    cell.setForeground(Qt.green)
                    # Cambiar fuente a negrita para el tema en reproducción
                    font = cell.font()
                    font.setBold(True)
                    cell.setFont(font)

    def set_playing_song(self, path: str):
        """Establece qué canción se está reproduciendo y refresca la vista para resaltarla."""
        self.playing_path = path
        # Volvemos a popular para actualizar los textos e indicadores
        self.populate_songs(self.songs)

    def _on_row_double_clicked(self, index):
        """Manejador interno de doble clic en una celda."""
        row = index.row()
        if 0 <= row < len(self.songs):
            self.song_selected.emit(row)
