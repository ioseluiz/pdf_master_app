from app.model.labels import (
    MAX_LABEL_CHARS, ELLIPSIS, shorten_filename, page_label, page_tooltip,
)

LONG = "00 20 00 - Instrucciones para Presentación de Propuestas y Calificación de Proponentes.docx"


def test_short_name_unchanged():
    assert shorten_filename("informe.docx") == "informe.docx"
    assert shorten_filename("x" * MAX_LABEL_CHARS) == "x" * MAX_LABEL_CHARS


def test_long_name_keeps_head_and_extension():
    short = shorten_filename(LONG)
    assert len(short) <= MAX_LABEL_CHARS
    assert ELLIPSIS in short
    assert short.startswith("00 20 00 - Instrucciones")
    assert short.endswith(".docx")


def test_long_name_without_extension():
    short = shorten_filename("a" * 80)
    assert len(short) <= MAX_LABEL_CHARS
    assert ELLIPSIS in short


def test_tiny_max_chars_does_not_crash():
    short = shorten_filename(LONG, max_chars=8)
    assert ELLIPSIS in short
    assert len(short) <= 10


def test_page_label_format():
    label = page_label("informe.docx", 3)
    assert label == "informe.docx\nPág 3"
    assert page_label(LONG, 1).endswith("\nPág 1")


def test_page_tooltip_contents():
    tip = page_tooltip(r"T:\jlmunoz\Secciones del DR\\" + LONG, 3, 12)
    lines = tip.split("\n")
    assert lines[0] == LONG
    assert lines[1] == "Página 3 de 12"
    assert lines[2] == r"T:\jlmunoz\Secciones del DR"


def test_page_tooltip_without_folder():
    assert page_tooltip("solo.pdf", 1, 1) == "solo.pdf\nPágina 1 de 1"


def test_page_tooltip_normalizes_forward_slashes():
    tip = page_tooltip("T:/jlmunoz/Secciones del DR/informe.docx", 1, 2)
    assert tip.split("\n")[2] == r"T:\jlmunoz\Secciones del DR"
