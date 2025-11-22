# -*- mode: python ; coding: utf-8 -*-
import sys
import os

# Detect pandoc installation
pandoc_path = None
if sys.platform == 'win32':
    # Common Windows paths for pandoc
    potential_paths = [
        r'C:\Users\{}\AppData\Local\Pandoc\pandoc.exe'.format(os.environ.get('USERNAME', '')),
        r'C:\Program Files\Pandoc\pandoc.exe',
        r'C:\Program Files (x86)\Pandoc\pandoc.exe',
    ]
    for path in potential_paths:
        if os.path.exists(path):
            pandoc_path = path
            break
else:
    # Linux/Mac - check common paths
    potential_paths = [
        '/usr/local/bin/pandoc',
        '/usr/bin/pandoc',
        '/opt/homebrew/bin/pandoc',  # Mac M1
        os.path.expanduser('~/.local/bin/pandoc'),
    ]
    for path in potential_paths:
        if os.path.exists(path):
            pandoc_path = path
            break

# Build binaries list
binaries_list = []
if pandoc_path:
    binaries_list.append((pandoc_path, '.'))
    print(f"Found pandoc at: {pandoc_path}")
else:
    print("Warning: pandoc not found. The executable will require pandoc to be installed separately.")

a = Analysis(
    ['pdf_converter_gui.py'],
    pathex=[],
    binaries=binaries_list,
    datas=[('style.css', '.'), ('logo.png', '.')],
    hiddenimports=['tkinter', 'tkinter.ttk', 'tkinter.filedialog', 'tkinter.messagebox'],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=['pandas', 'numpy', 'matplotlib', 'scipy'],  # Exclude large unused packages
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='PDF-Converter',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=None,
)
