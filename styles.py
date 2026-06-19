def get_dark_theme():
    """Retorna la hoja de estilos QSS para el tema oscuro premium."""
    return """
    /* Configuración General */
    QWidget {
        font-family: 'Segoe UI', 'Helvetica Neue', Arial, sans-serif;
        font-size: 13px;
        color: #F8FAFC; /* Slate 50 */
    }

    QMainWindow {
        background-color: #0F172A; /* Slate 900 */
    }

    /* Paneles y Tarjetas */
    QFrame#sidebarFrame, QFrame#playerFrame {
        background-color: #1E293B; /* Slate 800 */
        border-radius: 12px;
        border: 1px solid #334155; /* Slate 700 */
    }

    QFrame#controlsFrame {
        background-color: #1E293B;
        border-radius: 12px;
        border: 1px solid #334155;
    }

    /* Etiquetas */
    QLabel {
        font-weight: 500;
    }
    
    QLabel#appTitle {
        font-size: 20px;
        font-weight: 800;
        color: #F8FAFC;
        letter-spacing: 0.5px;
    }

    QLabel#songTitleLabel {
        font-size: 15px;
        font-weight: 700;
        color: #6366F1; /* Indigo 500 */
    }

    QLabel#songArtistLabel {
        font-size: 12px;
        color: #94A3B8; /* Slate 400 */
    }

    QLabel#timeLabel {
        font-size: 11px;
        font-family: 'Courier New', Courier, monospace;
        color: #94A3B8;
    }

    /* Botones Estándar */
    QPushButton {
        background-color: #334155; /* Slate 700 */
        color: #F8FAFC;
        border: 1px solid #475569;
        border-radius: 8px;
        padding: 8px 16px;
        font-weight: 600;
    }

    QPushButton:hover {
        background-color: #475569;
        border-color: #64748B;
    }

    QPushButton:pressed {
        background-color: #1E293B;
    }

    /* Botón de Acento (Destacado) */
    QPushButton#accentButton {
        background-color: #6366F1; /* Indigo 500 */
        border: 1px solid #4F46E5;
        font-weight: 700;
    }

    QPushButton#accentButton:hover {
        background-color: #4F46E5;
    }

    QPushButton#accentButton:pressed {
        background-color: #3730A3;
    }

    /* Botones de Control de Reproducción */
    QPushButton#playBtn {
        background-color: #10B981; /* Emerald 500 */
        border: none;
        min-width: 44px;
        min-height: 44px;
        max-width: 44px;
        max-height: 44px;
        border-radius: 22px;
        font-size: 18px;
    }

    QPushButton#playBtn:hover {
        background-color: #059669;
    }

    QPushButton#playBtn:pressed {
        background-color: #047857;
    }

    QPushButton#controlBtn {
        background-color: #334155;
        border: none;
        min-width: 36px;
        min-height: 36px;
        max-width: 36px;
        max-height: 36px;
        border-radius: 18px;
        font-size: 14px;
    }

    QPushButton#controlBtn:hover {
        background-color: #475569;
    }

    QPushButton#controlBtn:pressed {
        background-color: #1E293B;
    }

    /* ComboBoxes (Filtros) */
    QComboBox {
        background-color: #0F172A;
        border: 1px solid #334155;
        border-radius: 6px;
        padding: 6px 12px;
        color: #F8FAFC;
    }

    QComboBox:hover {
        border-color: #6366F1;
    }

    QComboBox::drop-down {
        subcontrol-origin: padding;
        subcontrol-position: top right;
        width: 20px;
        border-left: none;
    }

    QComboBox::down-arrow {
        image: none; /* Podemos dibujar un triángulo simple usando QSS */
        border-left: 4px solid transparent;
        border-right: 4px solid transparent;
        border-top: 5px solid #94A3B8;
        margin-right: 8px;
    }

    QComboBox QAbstractItemView {
        background-color: #1E293B;
        border: 1px solid #334155;
        selection-background-color: #6366F1;
        selection-color: white;
        outline: none;
    }

    /* Tabla de Canciones */
    QTableWidget {
        background-color: #0F172A;
        border: 1px solid #334155;
        border-radius: 8px;
        gridline-color: #1E293B;
        selection-background-color: #312E81; /* Indigo oscuro para selección */
        selection-color: #F8FAFC;
        outline: none;
    }

    QTableWidget::item {
        padding: 8px 12px;
        border-bottom: 1px solid #1E293B;
    }

    QTableWidget::item:selected {
        background-color: #4F46E5; /* Indigo para destacar */
        font-weight: 600;
    }

    QHeaderView::section {
        background-color: #1E293B;
        color: #94A3B8;
        padding: 8px 12px;
        border: none;
        border-bottom: 2px solid #334155;
        font-weight: 700;
        text-align: left;
    }

    /* Control Deslizante (Slider de Progreso) */
    QSlider::groove:horizontal {
        height: 6px;
        background: #334155;
        border-radius: 3px;
    }

    QSlider::sub-page:horizontal {
        background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #818CF8, stop:1 #6366F1);
        border-radius: 3px;
    }

    QSlider::handle:horizontal {
        background: #F8FAFC;
        border: 1px solid #CBD5E1;
        width: 14px;
        height: 14px;
        margin: -4px 0;
        border-radius: 7px;
    }

    QSlider::handle:horizontal:hover {
        background: #6366F1;
        border-color: #F8FAFC;
        transform: scale(1.2);
    }

    /* Control de Volumen (Más pequeño) */
    QSlider::groove:horizontal#volumeSlider {
        height: 4px;
        background: #475569;
    }

    QSlider::sub-page:horizontal#volumeSlider {
        background: #10B981; /* Verde esmeralda */
    }

    QSlider::handle:horizontal#volumeSlider {
        width: 10px;
        height: 10px;
        margin: -3px 0;
        border-radius: 5px;
    }

    /* Scrollbars elegantes */
    QScrollBar:vertical {
        background-color: #0F172A;
        width: 10px;
        margin: 0px;
    }

    QScrollBar::handle:vertical {
        background-color: #334155;
        min-height: 20px;
        border-radius: 5px;
    }

    QScrollBar::handle:vertical:hover {
        background-color: #475569;
    }

    QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
        height: 0px;
    }
    
    QScrollBar:horizontal {
        background-color: #0F172A;
        height: 10px;
        margin: 0px;
    }

    QScrollBar::handle:horizontal {
        background-color: #334155;
        min-width: 20px;
        border-radius: 5px;
    }

    QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {
        width: 0px;
    }
    """
