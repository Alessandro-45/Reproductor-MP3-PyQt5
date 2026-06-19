from PyQt5.QtMultimedia import QMediaPlayer, QMediaContent
from PyQt5.QtCore import QObject, pyqtSignal, QUrl

class AudioPlayer(QObject):
    """
    Controlador de reproducción que envuelve QMediaPlayer.
    Maneja la lista de reproducción activa y emite señales de estado para la UI.
    """
    # Señales para notificar cambios a la interfaz de usuario
    song_changed = pyqtSignal(dict)       # Emite la canción actual al cambiar
    position_changed = pyqtSignal(int)    # Posición actual en milisegundos
    duration_changed = pyqtSignal(int)    # Duración total en milisegundos
    state_changed = pyqtSignal(int)       # Estado de reproducción (PlayingState, etc.)

    def __init__(self):
        super().__init__()
        self.player = QMediaPlayer(None, QMediaPlayer.StreamPlayback)
        
        self.playlist = []       # Lista de diccionarios de canciones activas
        self.current_index = -1  # Índice de la canción en reproducción

        # Conectar señales del QMediaPlayer a nuestros métodos internos
        self.player.positionChanged.connect(self.position_changed.emit)
        self.player.durationChanged.connect(self.duration_changed.emit)
        self.player.stateChanged.connect(self.state_changed.emit)
        self.player.mediaStatusChanged.connect(self._handle_media_status)

    def set_playlist(self, songs: list, start_index: int = 0):
        """Define la lista de canciones a reproducir y establece el índice inicial."""
        self.playlist = songs
        if 0 <= start_index < len(self.playlist):
            self.current_index = start_index
        else:
            self.current_index = 0 if self.playlist else -1

    def play_song_at_index(self, index: int):
        """Carga e inicia la reproducción de una canción por su índice en la lista."""
        if not self.playlist or index < 0 or index >= len(self.playlist):
            return

        self.current_index = index
        song = self.playlist[self.current_index]
        
        # Cargar el archivo de audio
        url = QUrl.fromLocalFile(song["path"])
        content = QMediaContent(url)
        
        self.player.setMedia(content)
        self.player.play()
        
        # Notificar a la UI
        self.song_changed.emit(song)

    def play(self):
        """Reproduce o reanuda la canción actual."""
        if self.player.mediaStatus() == QMediaPlayer.NoMedia and self.playlist:
            # Si no hay media cargada, reproducimos la primera
            self.play_song_at_index(0)
        else:
            self.player.play()

    def pause(self):
        """Pausa la reproducción."""
        self.player.pause()

    def stop(self):
        """Detiene la reproducción por completo."""
        self.player.stop()

    def next(self):
        """Avanza a la siguiente canción en la lista activa (con bucle)."""
        if not self.playlist:
            return
        next_index = (self.current_index + 1) % len(self.playlist)
        self.play_song_at_index(next_index)

    def prev(self):
        """Retrocede a la canción anterior (con bucle)."""
        if not self.playlist:
            return
        prev_index = (self.current_index - 1 + len(self.playlist)) % len(self.playlist)
        self.play_song_at_index(prev_index)

    def set_position(self, position_ms: int):
        """Desplaza la posición de reproducción (en milisegundos)."""
        self.player.setPosition(position_ms)

    def set_volume(self, volume: int):
        """Establece el volumen (0 a 100)."""
        # Asegurar límites del volumen
        volume = max(0, min(100, volume))
        self.player.setVolume(volume)

    def get_current_song(self):
        """Retorna la canción en reproducción o None."""
        if 0 <= self.current_index < len(self.playlist):
            return self.playlist[self.current_index]
        return None

    def _handle_media_status(self, status):
        """Maneja el fin de la canción actual para pasar a la siguiente."""
        if status == QMediaPlayer.EndOfMedia:
            self.next()
