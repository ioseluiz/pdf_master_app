"""Textos de las miniaturas (etiqueta visible y tooltip). Sin dependencias de Qt."""
import os

MAX_LABEL_CHARS = 38
# Con espacios alrededor para que Qt pueda partir la línea ahí al envolver.
ELLIPSIS = " … "


def shorten_filename(name, max_chars=MAX_LABEL_CHARS):
    """Acorta un nombre de archivo con elipsis en el medio, conservando el inicio
    (p. ej. el código de sección) y el final con la extensión."""
    if len(name) <= max_chars:
        return name
    stem, ext = os.path.splitext(name)
    # El final conserva la extensión y unos caracteres del nombre para contexto.
    tail_len = min(len(name), max(len(ext) + 6, 11))
    head_len = max_chars - tail_len - len(ELLIPSIS)
    if head_len < 4:
        head_len = max(4, max_chars - len(ELLIPSIS) - 4)
        tail_len = max_chars - head_len - len(ELLIPSIS)
    return f"{name[:head_len].rstrip()}{ELLIPSIS}{name[-tail_len:].lstrip()}"


def page_label(name, page_num):
    """Etiqueta bajo la miniatura: nombre acortado y número de página."""
    return f"{shorten_filename(name)}\nPág {page_num}"


def page_tooltip(path, page_num, total_pages):
    """Tooltip con el nombre completo, la página y la carpeta de origen."""
    path = os.path.normpath(path)  # Qt entrega rutas con "/"; mostrar estilo Windows
    name = os.path.basename(path)
    folder = os.path.dirname(path)
    lines = [name, f"Página {page_num} de {total_pages}"]
    if folder:
        lines.append(folder)
    return "\n".join(lines)
