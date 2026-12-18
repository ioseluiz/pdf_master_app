# -*- mode: python ; coding: utf-8 -*-
import sys

IS_MAC = sys.platform == 'darwin'
IS_WIN = sys.platform == 'win32'

datas = [('assets/icon.ico', 'assets')]
if IS_WIN:
    datas.append(('assets/wizard_small.bmp', 'assets'))

hiddenimports = [
    'PyQt6',
    'PyQt6.QtCore',
    'PyQt6.QtGui',
    'PyQt6.QtWidgets',
    'PyQt6.sip',
]
if IS_WIN:
    # pywin32 (conversión Word -> PDF vía COM)
    hiddenimports += ['win32com.client', 'pythoncom', 'pywintypes']

a = Analysis(
    ['main.py'],
    pathex=[],
    binaries=[],
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    # Evita que PyInstaller recoja otros bindings Qt presentes en el entorno
    # (PySide6/PyQt5): no admite dos bindings en el mismo ejecutable.
    excludes=['PySide6', 'PySide2', 'PyQt5', 'tkinter'],
    noarchive=False,
    optimize=0,
)

pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='PDFMaster_App',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=not IS_MAC,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon='assets/icon.ico',
)

coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=not IS_MAC,
    upx_exclude=[],
    name='PDFMaster_App',
)

if IS_MAC:
    # PyInstaller convierte el .ico a .icns automáticamente si Pillow está instalado.
    app = BUNDLE(
        coll,
        name='PDFMaster.app',
        icon='assets/icon.ico',
        bundle_identifier='com.pdfmaster.app',
        info_plist={
            'CFBundleName': 'PDF Master',
            'CFBundleDisplayName': 'PDF Master',
            'NSHighResolutionCapable': True,
            'LSMinimumSystemVersion': '11.0',
        },
    )
