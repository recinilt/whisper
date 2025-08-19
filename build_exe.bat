@echo off
echo YouTube Transkript Olusturucu - EXE Build Script
echo ================================================

echo.
echo 1. Gerekli kutuphaneler yukleniyor...
pip install -r requirements.txt

echo.
echo 2. PyInstaller ile exe olusturuluyor...
echo Bu islem 10-15 dakika surebilir...

pyinstaller build_exe.spec --clean --noconfirm

echo.
echo 3. Build tamamlandi!
echo.

if exist "dist\YouTube_Transkript_Olusturucu.exe" (
    echo ✓ EXE dosyasi basariyla olusturuldu: dist\YouTube_Transkript_Olusturucu.exe
    echo.
    echo Dosya boyutu:
    dir "dist\YouTube_Transkript_Olusturucu.exe" | find ".exe"
    echo.
    echo EXE dosyasi kullanima hazir!
    echo.
    echo ONEMLI NOTLAR:
    echo - Ilk calistirmada Windows Defender uyarisi verebilir
    echo - GPU destegi icin CUDA kurulu olmali
    echo - FFmpeg PATH'e eklenmelidir
    echo.
    pause
) else (
    echo ✗ EXE olusturma basarisiz!
    echo Build loglarini kontrol edin.
    pause
)