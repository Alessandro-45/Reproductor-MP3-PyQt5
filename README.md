# MelodyFlow - Reproductor MP3 en PyQt5

Un reproductor de archivos MP3 sencillo, moderno y completamente modular, desarrollado en Python utilizando **PyQt5** para la interfaz gráfica y **tinytag** para la extracción de metadatos de las canciones.

## 🚀 Características
- **Control de reproducción**: Reproducir (Play), Pausar, Detener (Stop), canción Siguiente (Next) y canción Anterior (Prev).
- **Lista de reproducción inteligente**: Avanza automáticamente a la siguiente canción al terminar el tema actual.
- **Filtros avanzados**: Búsqueda instantánea y filtrado por **Artista**, **Género**, **Año** y **Duración** (cortos, medianos, largos).
- **Diseño Premium**: Interfaz moderna con tema oscuro basada en tonos Slate e Indigo, con componentes completamente personalizados mediante QSS (Qt Style Sheets).
- **Persistencia**: Recuerda el último directorio de música escaneado.
- **Arquitectura Modular**: Código organizado en módulos independientes para el backend de audio, base de datos y la interfaz de usuario.

---

## 🛠️ Requisitos e Instalación

1. Asegúrate de tener Python 3.10+ instalado.
2. Instala las dependencias necesarias:
   ```bash
   pip install PyQt5 tinytag
   ```

---

## 💻 Ejecución

Para iniciar el reproductor, simplemente corre el punto de entrada principal:
```bash
python main.py
```

---

## 📂 Estructura del Proyecto
```
├── main.py                 # Inicialización y arranque del programa
├── database.py             # Escaneo de metadatos con tinytag y filtros
├── player.py               # Lógica de reproducción (QMediaPlayer)
├── styles.py               # Hoja de estilos oscuros QSS
└── ui/                     # Widgets y layouts de la interfaz
    ├── __init__.py
    ├── main_window.py      # Ventana principal y sincronización de señales
    ├── filter_panel.py     # Barra lateral con controles de filtrado
    ├── playlist_table.py   # Tabla dinámica con la lista de temas
    └── controls_bar.py     # Controles inferiores (play, volumen, progreso)
```
