from PyQt5.QtWidgets import QFrame, QHBoxLayout, QVBoxLayout, QPushButton, QLabel, QSlider, QWidget
from PyQt5.QtCore import pyqtSignal, Qt
from PyQt5.QtMultimedia import QMediaPlayer

def format_ms(ms: int) -> str:
    """Convierte milisegundos a formato MM:SS."""
    if not ms or ms < 0:
        return "00:00"
    secs = ms // 1000
    mins = secs // 60
    secs = secs % 60
    return f"{mins:02d}:{secs:02d}"


class ControlsBar(QFrame):
    """
    Panel inferior que contiene los controles de reproducción,
    barra de progreso de pista y el volumen.
    """
    # Señales para notificar a la ventana principal
    play_requested = pyqtSignal()
    pause_requested = pyqtSignal()
    stop_requested = pyqtSignal()
    next_requested = pyqtSignal()
    prev_requested = pyqtSignal()
    seek_requested = pyqtSignal(int)      # Posición en milisegundos
    volume_changed = pyqtSignal(int)      # Volumen (0-100)

    def __init__(self):
        super().__init__()
        self.setObjectName("controlsFrame")
        self.setFixedHeight(125)
        
        self.total_duration_ms = 0
        self.is_slider_pressed = False
        self.is_muted = False
        self.last_volume = 70  # Guardar volumen antes de mutear
        self.playing_state = QMediaPlayer.StoppedState

        self.init_ui()

    def init_ui(self):
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(10, 8, 10, 10)
        main_layout.setSpacing(6)

        # Fila Superior: Info de la canción a la izquierda, tiempo a la derecha
        info_row = QHBoxLayout()
        
        info_widget = QWidget()
        info_layout = QVBoxLayout(info_widget)
        info_layout.setContentsMargins(0, 0, 0, 0)
        info_layout.setSpacing(2)
        
        self.lbl_song_title = QLabel("Sin reproducir")
        self.lbl_song_title.setObjectName("songTitleLabel")
        info_layout.addWidget(self.lbl_song_title)
        
        self.lbl_song_artist = QLabel("-")
        self.lbl_song_artist.setObjectName("songArtistLabel")
        info_layout.addWidget(self.lbl_song_artist)
        
        info_row.addWidget(info_widget, 1)

        # Indicador de Tiempo
        self.lbl_time = QLabel("00:00 / 00:00")
        self.lbl_time.setObjectName("timeLabel")
        self.lbl_time.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
        info_row.addWidget(self.lbl_time)
        
        main_layout.addLayout(info_row)

        # Fila Media: Barra de Progreso (Slider)
        self.slider_progress = QSlider(Qt.Horizontal)
        self.slider_progress.setRange(0, 1000)
        self.slider_progress.sliderPressed.connect(self._on_slider_pressed)
        self.slider_progress.sliderReleased.connect(self._on_slider_released)
        main_layout.addWidget(self.slider_progress)

        # Fila Inferior: Botones de control y Volumen
        controls_row = QHBoxLayout()
        controls_row.setContentsMargins(0, 4, 0, 0)

        # Botones de control (Play, Pause, Stop, Prev, Next)
        buttons_widget = QWidget()
        buttons_layout = QHBoxLayout(buttons_widget)
        buttons_layout.setContentsMargins(0, 0, 0, 0)
        buttons_layout.setSpacing(12)

        self.btn_prev = QPushButton("⏮")
        self.btn_prev.setObjectName("controlBtn")
        self.btn_prev.setToolTip("Anterior")
        self.btn_prev.clicked.connect(self.prev_requested.emit)
        buttons_layout.addWidget(self.btn_prev)

        self.btn_play = QPushButton("▶")
        self.btn_play.setObjectName("playBtn")
        self.btn_play.setToolTip("Reproducir / Pausa")
        self.btn_play.clicked.connect(self._on_play_pause_clicked)
        buttons_layout.addWidget(self.btn_play)

        self.btn_stop = QPushButton("⏹")
        self.btn_stop.setObjectName("controlBtn")
        self.btn_stop.setToolTip("Detener")
        self.btn_stop.clicked.connect(self.stop_requested.emit)
        buttons_layout.addWidget(self.btn_stop)

        self.btn_next = QPushButton("⏭")
        self.btn_next.setObjectName("controlBtn")
        self.btn_next.setToolTip("Siguiente")
        self.btn_next.clicked.connect(self.next_requested.emit)
        buttons_layout.addWidget(self.btn_next)

        controls_row.addWidget(buttons_widget, 0, Qt.AlignLeft)

        # Espaciador central
        controls_row.addStretch(1)

        # Control de Volumen (Bocina + Slider)
        volume_widget = QWidget()
        volume_layout = QHBoxLayout(volume_widget)
        volume_layout.setContentsMargins(0, 0, 0, 0)
        volume_layout.setSpacing(8)

        self.btn_mute = QPushButton("🔊")
        self.btn_mute.setObjectName("controlBtn")
        self.btn_mute.setToolTip("Silenciar")
        self.btn_mute.clicked.connect(self._on_mute_clicked)
        volume_layout.addWidget(self.btn_mute)

        self.slider_volume = QSlider(Qt.Horizontal)
        self.slider_volume.setObjectName("volumeSlider")
        self.slider_volume.setRange(0, 100)
        self.slider_volume.setValue(70)
        self.slider_volume.setFixedWidth(100)
        self.slider_volume.valueChanged.connect(self._on_volume_slider_changed)
        volume_layout.addWidget(self.slider_volume)

        controls_row.addWidget(volume_widget, 0, Qt.AlignRight)

        main_layout.addLayout(controls_row)

    def update_track_info(self, song: dict):
        """Actualiza la información textual de la canción en reproducción."""
        self.lbl_song_title.setText(song["title"])
        self.lbl_song_artist.setText(song["artist"])
        self.lbl_time.setText(f"00:00 / {format_ms(int(song['duration'] * 1000))}")
        self.slider_progress.setValue(0)

    def set_duration(self, duration_ms: int):
        """Actualiza el rango máximo del slider de progreso con la duración real."""
        self.total_duration_ms = duration_ms
        self.slider_progress.setMaximum(duration_ms)

    def set_position(self, position_ms: int):
        """Actualiza la posición del slider y el tiempo actual de reproducción."""
        if not self.is_slider_pressed:
            self.slider_progress.setValue(position_ms)
        
        # Actualizar la etiqueta de tiempo
        time_str = f"{format_ms(position_ms)} / {format_ms(self.total_duration_ms)}"
        self.lbl_time.setText(time_str)

    def set_playback_state(self, state: int):
        """Actualiza el icono del botón de reproducción basado en el estado."""
        self.playing_state = state
        if state == QMediaPlayer.PlayingState:
            self.btn_play.setText("⏸")
        else:
            self.btn_play.setText("▶")

    def _on_play_pause_clicked(self):
        """Invoca reproducir o pausar según el estado actual."""
        if self.playing_state == QMediaPlayer.PlayingState:
            self.pause_requested.emit()
        else:
            self.play_requested.emit()

    def _on_slider_pressed(self):
        """Establece bandera indicando que el usuario arrastra la barra."""
        self.is_slider_pressed = True

    def _on_slider_released(self):
        """Libera la bandera e indica la nueva posición deseada para reproducir."""
        self.is_slider_pressed = False
        self.seek_requested.emit(self.slider_progress.value())

    def _on_volume_slider_changed(self, value: int):
        """Maneja el volumen manual e interactúa con el botón de mute."""
        if value == 0:
            self.btn_mute.setText("🔇")
            self.is_muted = True
        else:
            self.btn_mute.setText("🔊")
            self.is_muted = False
            self.last_volume = value
        self.volume_changed.emit(value)

    def _on_mute_clicked(self):
        """Muta o des-muta el audio restaurando el volumen previo."""
        if self.is_muted:
            self.btn_mute.setText("🔊")
            self.slider_volume.setValue(self.last_volume)
            self.is_muted = False
        else:
            self.btn_mute.setText("🔇")
            self.last_volume = self.slider_volume.value()
            self.slider_volume.setValue(0)
            self.is_muted = True
