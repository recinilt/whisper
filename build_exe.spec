# -*- mode: python ; coding: utf-8 -*-
# YouTube Transkript Oluşturucu - PyInstaller Spec Dosyası

import os
import sys
from PyInstaller.utils.hooks import collect_all, collect_data_files, collect_submodules

# Whisper ve diğer kütüphaneler için veri dosyalarını topla
datas = []
datas += collect_data_files('whisper')
datas += collect_data_files('transformers')
datas += collect_data_files('pyannote')
datas += collect_data_files('datasets')
datas += collect_data_files('librosa')

# Tüm modülleri topla
hiddenimports = []
hiddenimports += collect_submodules('whisper')
hiddenimports += collect_submodules('transformers')
hiddenimports += collect_submodules('pyannote')
hiddenimports += collect_submodules('torch')
hiddenimports += collect_submodules('librosa')
hiddenimports += collect_submodules('scipy')
hiddenimports += collect_submodules('numpy')
hiddenimports += collect_submodules('yt_dlp')

# Ek gizli importlar
hiddenimports += [
    'torch.nn.functional',
    'torch.utils.data',
    'transformers.models',
    'transformers.tokenization_utils_base',
    'pyannote.audio.core',
    'pyannote.audio.pipelines',
    'librosa.core',
    'librosa.feature',
    'scipy.signal',
    'scipy.io.wavfile',
    'numpy.core',
    'sqlite3',
    'uuid',
    'json',
    'base64',
    'urllib',
    'ssl',
    'certifi'
]

a = Analysis(
    ['paste.txt'],  # Ana Python dosyanızın adı
    pathex=[],
    binaries=[],
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[
        'matplotlib',
        'IPython',
        'jupyter',
        'notebook',
        'pandas',
        'seaborn',
        'plotly',
        'bokeh'
    ],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=None,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=None)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name='YouTube_Transkript_Olusturucu',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=True,  # Konsol uygulaması olarak çalışacak
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=None,  # İsterseniz .ico dosyası ekleyebilirsiniz
)