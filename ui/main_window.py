import os
from PyQt5.QtWidgets import QMainWindow, QWidget, QHBoxLayout, QVBoxLayout, QFileDialog, QMessageBox
from PyQt5.QtCore import QSettings

from database import MusicLibrary
from player import AudioPlayer
from ui.filter_panel import FilterPanel
from ui.playlist_table import PlaylistTable
from ui.controls_bar import ControlsBar
from styles import get_dark_theme

class MainWindow(QMainWindow):
    """
    Ventana principal del reproductor.
    Orquesta los componentes del UI y el motor de audio.
    """
    def __init__(self):
        super().__init__()
        self.setWindowTitle("MelodyFlow - Reproductor MP3")
        self.setMinimumSize(950, 600)
        
        # Instanciar el core del reproductor
        self.library = MusicLibrary()
        self.player = AudioPlayer()
        
        # Persistencia de configuraciones (Carpeta de música)
        self.settings = QSettings("Antigravity", "MelodyFlowPlayer")

        self.init_ui()
        self.connect_signals()
        
        # Aplicar el tema oscuro
        self.setStyleSheet(get_dark_theme())
        
        # Cargar última carpeta si existe
        self.load_saved_directory()

    def init_ui(self):
        # Widget e instanciación del Layout Principal
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        main_layout = QHBoxLayout(central_widget)
        main_layout.setContentsMargins(16, 16, 16, 16)
        main_layout.setSpacing(16)

        # Panel Izquierdo: Filtros
        self.filter_panel = FilterPanel()
        main_layout.addWidget(self.filter_panel)

        # Panel Derecho: Canciones y Controles (Vertical)
        right_panel = QWidget()
        right_layout = QVBoxLayout(right_panel)
        right_layout.setContentsMargins(0, 0, 0, 0)
        right_layout.setSpacing(16)

        # Tabla de Playlist
        self.playlist_table = PlaylistTable()
        right_layout.addWidget(self.playlist_table, 1)

        # Barra de Controles
        self.controls_bar = ControlsBar()
        right_layout.addWidget(self.controls_bar, 0)

        main_layout.addWidget(right_panel, 1)

    def connect_signals(self):
        # Conexiones del panel de filtros
        self.filter_panel.folder_requested.connect(self.select_folder)
        self.filter_panel.filters_changed.connect(self.apply_filters)
        
        # Conexiones de la tabla de playlist
        self.playlist_table.song_selected.connect(self.play_selected_song)

        # Conexiones del controlador de audio
        self.player.song_changed.connect(self.on_song_changed)
        self.player.position_changed.connect(self.controls_bar.set_position)
        self.player.duration_changed.connect(self.controls_bar.set_duration)
        self.player.state_changed.connect(self.controls_bar.set_playback_state)

        # Conexiones de la barra de controles hacia el reproductor
        self.controls_bar.play_requested.connect(self.player.play)
        self.controls_bar.pause_requested.connect(self.player.pause)
        self.controls_bar.stop_requested.connect(self.player.stop)
        self.controls_bar.next_requested.connect(self.player.next)
        self.controls_bar.prev_requested.connect(self.player.prev)
        self.controls_bar.seek_requested.connect(self.player.set_position)
        self.controls_bar.volume_changed.connect(self.player.set_volume)

    def select_folder(self):
        """Abre un diálogo para que el usuario elija su directorio de música."""
        last_dir = self.settings.value("last_directory", "")
        folder_path = QFileDialog.getExistingDirectory(self, "Seleccionar Carpeta de Música", last_dir)
        
        if folder_path:
            # Guardar en configuración persistente
            self.settings.setValue("last_directory", folder_path)
            self.load_directory(folder_path)

    def load_saved_directory(self):
        """Intenta cargar el último directorio de música guardado en QSettings."""
        last_dir = self.settings.value("last_directory", "")
        if last_dir and os.path.isdir(last_dir):
            self.load_directory(last_dir)

    def load_directory(self, folder_path: str):
        """Escanea e importa todas las canciones del directorio indicado."""
        self.filter_panel.set_current_folder(folder_path)
        self.library.scan_directory(folder_path)
        
        # Actualizar opciones de filtros en el panel lateral
        artists = self.library.get_unique_artists()
        genres = self.library.get_unique_genres()
        years = self.library.get_unique_years()
        
        self.filter_panel.update_filters(artists, genres, years)
        
        # Limpiar filtros anteriores si los había
        self.filter_panel.clear_filters()
        
        # Rellenar lista inicial en la tabla
        songs_dicts = [song.to_dict() for song in self.library.all_songs]
        self.playlist_table.populate_songs(songs_dicts)
        
        # Actualizar contador de canciones
        self.filter_panel.update_stats(len(self.library.all_songs), len(self.library.all_songs))
        
        # Establecer la playlist por defecto en el reproductor (parada al principio)
        self.player.stop()
        self.player.set_playlist(songs_dicts, start_index=0)
        
        # Sincronizar el volumen por defecto con el slider de la barra de controles
        self.player.set_volume(self.controls_bar.slider_volume.value())

    def apply_filters(self, artist, genre, year, duration):
        """Aplica los filtros sobre la colección de canciones y refresca la interfaz."""
        filtered_songs = self.library.filter_songs(artist, genre, year, duration)
        songs_dicts = [song.to_dict() for song in filtered_songs]
        
        # Actualizar tabla
        self.playlist_table.populate_songs(songs_dicts)
        
        # Actualizar contador
        self.filter_panel.update_stats(len(filtered_songs), len(self.library.all_songs))
        
        # Actualizar la playlist del reproductor conservando la canción activa si es posible
        current_song = self.player.get_current_song()
        new_index = -1
        if current_song:
            for idx, song in enumerate(songs_dicts):
                if song["path"] == current_song["path"]:
                    new_index = idx
                    break
        
        # Actualizar sin detener la reproducción
        self.player.set_playlist(songs_dicts, start_index=new_index)

    def play_selected_song(self, row: int):
        """Reproduce la canción seleccionada por doble clic en la tabla."""
        songs_dicts = [song.to_dict() for song in self.library.filtered_songs]
        
        # Actualizar el playlist actual del reproductor
        self.player.set_playlist(songs_dicts, start_index=row)
        self.player.play_song_at_index(row)

    def on_song_changed(self, song: dict):
        """Se activa al cambiar la canción. Sincroniza la barra de controles y la tabla."""
        self.controls_bar.update_track_info(song)
        self.playlist_table.set_playing_song(song["path"])

    def closeEvent(self, event):
        """Manejador del evento de cerrado de la ventana para detener el audio."""
        self.player.stop()
        event.accept()
