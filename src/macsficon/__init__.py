from PyQt6.QtGui import QPixmap, QIcon
from .macsficon_native import get_sf_symbol_png
from io import BytesIO

def get_icon(symbol_name: str, size: int = 24) -> QIcon:
    """Return QIcon from SF Symbol macOS"""
    data = get_sf_symbol_png(symbol_name, size)
    if not data:
        return QIcon()
    pixmap = QPixmap()
    pixmap.loadFromData(data, "PNG")
    return QIcon(pixmap)
