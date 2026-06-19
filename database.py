import os
from tinytag import TinyTag

class Song:
    """Clase que representa una canción con sus metadatos."""
    def __init__(self, filepath: str):
        self.path = filepath
        self.filename = os.path.basename(filepath)
        self.title = os.path.splitext(self.filename)[0]
        self.artist = "Desconocido"
        self.album = "Desconocido"
        self.genre = "Desconocido"
        self.year = "Desconocido"
        self.duration = 0.0  # Duración en segundos

        self._read_metadata()

    def _read_metadata(self):
        """Intenta leer las etiquetas ID3 con tinytag con fallbacks seguros."""
        try:
            tag = TinyTag.get(self.path)
            if tag.title:
                self.title = tag.title.strip()
            if tag.artist:
                self.artist = tag.artist.strip()
            if tag.album:
                self.album = tag.album.strip()
            if tag.genre:
                self.genre = tag.genre.strip()
            if tag.year:
                # Extraer año numérico si es posible
                year_str = str(tag.year).strip()
                if year_str and year_str.isdigit():
                    self.year = year_str
                elif len(year_str) >= 4 and year_str[:4].isdigit():
                    self.year = year_str[:4]
                else:
                    self.year = "Desconocido"
            if tag.duration:
                self.duration = tag.duration
        except Exception as e:
            # Si falla tinytag, mantenemos los valores por defecto basados en el nombre
            print(f"Error al leer metadatos de {self.filename}: {e}")

    def to_dict(self):
        """Retorna la canción representada como un diccionario."""
        return {
            "title": self.title,
            "artist": self.artist,
            "album": self.album,
            "genre": self.genre,
            "year": self.year,
            "duration": self.duration,
            "path": self.path,
            "filename": self.filename
        }


class MusicLibrary:
    """Gestor de la colección de canciones y operaciones de filtrado."""
    def __init__(self):
        self.all_songs = []
        self.filtered_songs = []

    def scan_directory(self, directory_path: str):
        """Busca recursivamente archivos MP3 en la ruta y extrae sus metadatos."""
        self.all_songs = []
        if not os.path.isdir(directory_path):
            self.filtered_songs = []
            return

        for root, _, files in os.walk(directory_path):
            for file in files:
                if file.lower().endswith(".mp3"):
                    full_path = os.path.join(root, file)
                    song = Song(full_path)
                    self.all_songs.append(song)
        
        # Por defecto, al escanear, la lista filtrada es toda la colección
        self.filtered_songs = list(self.all_songs)

    def get_unique_artists(self):
        """Retorna una lista ordenada de artistas únicos."""
        artists = {song.artist for song in self.all_songs}
        return sorted(list(artists))

    def get_unique_genres(self):
        """Retorna una lista ordenada de géneros únicos."""
        genres = {song.genre for song in self.all_songs}
        return sorted(list(genres))

    def get_unique_years(self):
        """Retorna una lista ordenada de años únicos."""
        years = {song.year for song in self.all_songs if song.year != "Desconocido"}
        return sorted(list(years), reverse=True)

    def filter_songs(self, artist="Todos", genre="Todos", year="Todos", duration_cat="Todos"):
        """
        Filtra las canciones según los criterios y guarda el resultado.
        duration_cat puede ser: 'Todos', 'Corto (< 3 min)', 'Medio (3-5 min)', 'Largo (> 5 min)'
        """
        filtered = []
        for song in self.all_songs:
            # Filtro de Artista
            if artist != "Todos" and song.artist != artist:
                continue
            
            # Filtro de Género
            if genre != "Todos" and song.genre != genre:
                continue

            # Filtro de Año
            if year != "Todos" and song.year != year:
                continue

            # Filtro de Duración
            if duration_cat != "Todos":
                dur_min = song.duration / 60.0
                if duration_cat == "Corto (< 3 min)" and dur_min >= 3.0:
                    continue
                elif duration_cat == "Medio (3-5 min)" and (dur_min < 3.0 or dur_min > 5.0):
                    continue
                elif duration_cat == "Largo (> 5 min)" and dur_min <= 5.0:
                    continue

            filtered.append(song)

        self.filtered_songs = filtered
        return self.filtered_songs
